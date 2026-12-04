# RanSource/Lib_Network/s_CDbActionUser.cpp — part 1

[Back to file index](s_CDbActionUser.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L2) `s_CDbAction.h` — relative-exact: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L4) `s_CSessionServer.h` — relative-exact: [RanSource/Lib_Network/s_CSessionServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CSessionServer.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L5) `s_CFieldServer.h` — relative-exact: [RanSource/Lib_Network/s_CFieldServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CFieldServer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L6) `s_CAgentServer.h` — relative-exact: [RanSource/Lib_Network/s_CAgentServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CAgentServer.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L7) `../Lib_Client/G-Logic/GLCharData.h` — relative-exact: [RanSource/Lib_Client/G-Logic/GLCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharData.h)


## Types, fields, declarations, enumerators and macros
- [L11–12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L11-L12) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L10) `#ifdef _DEBUG`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L11) `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L12) `#endif`


## Function list
- [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L18-L28) `CAddLogServerState::CAddLogServerState( int nSGNum, int nSvrNum, int nUserNum, int nUserMax ) : m_nSGNum( nSGNum ) , m_nSvrNum( nSvrNum ) , m_nUserNum( nUserNum ) , m_nUserMax( nUserMax )` → [`CAddLogServerState`](../../symbols/c8.md#sym-c82053cebfb58e67db9f24f1d0309cde17887e23)
- [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L30-L34) `int CAddLogServerState::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L38-L41) `CUserChaNumDecrease::CUserChaNumDecrease(int nUserNum)` → [`CUserChaNumDecrease`](../../symbols/e9.md#sym-e95dc3c0c25e811d965e6bbecf70f2b3c1b8334e)
- [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L43-L46) `int CUserChaNumDecrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L50-L53) `CAgentUserChaNumDecrease::CAgentUserChaNumDecrease(int nUserNum)` → [`CAgentUserChaNumDecrease`](../../symbols/05.md#sym-050df1f7441dc846c0548780a05673d782670cb3)
- [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L55-L58) `int CAgentUserChaNumDecrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L62-L65) `CUserTestChaNumDecrease::CUserTestChaNumDecrease(int nUserNum)` → [`CUserTestChaNumDecrease`](../../symbols/0a.md#sym-0a542ab44f1daac6756210590c782be2f2425500)
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L67-L70) `int CUserTestChaNumDecrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L74-L77) `CAgentUserTestChaNumDecrease::CAgentUserTestChaNumDecrease(int nUserNum)` → [`CAgentUserTestChaNumDecrease`](../../symbols/41.md#sym-41a0f76d06b4c5b2dac39f95f327573e31230a7d)
- [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L79-L82) `int CAgentUserTestChaNumDecrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L86-L89) `CUserChaNumIncrease::CUserChaNumIncrease(int nUserNum)` → [`CUserChaNumIncrease`](../../symbols/49.md#sym-49785a9ca93cbe7024d969bfd464bbc3eca19938)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L91-L94) `int CUserChaNumIncrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L98-L101) `CAgentUserChaNumIncrease::CAgentUserChaNumIncrease(int nUserNum)` → [`CAgentUserChaNumIncrease`](../../symbols/44.md#sym-441d2f05818df8a268fd39e8d2e1c06015763a0b)
- [L103–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L103-L106) `int CAgentUserChaNumIncrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L111-L114) `CUserTestChaNumIncrease::CUserTestChaNumIncrease(int nUserNum)` → [`CUserTestChaNumIncrease`](../../symbols/dc.md#sym-dcba71b85e4b439121777bc00c657d90c7056731)
- [L116–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L116-L119) `int CUserTestChaNumIncrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L123–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L123-L126) `CAgentUserTestChaNumIncrease::CAgentUserTestChaNumIncrease(int nUserNum)` → [`CAgentUserTestChaNumIncrease`](../../symbols/42.md#sym-42c80c0bc140f50c10dc05e2908f7c9b556a826b)
- [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L128-L131) `int CAgentUserTestChaNumIncrease::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L135-L140) `CUserUpdateCha::CUserUpdateCha(int nUserNum, const char* szCharName)` → [`CUserUpdateCha`](../../symbols/1e.md#sym-1ead67efad07b12cfc34ba026642f94cf226d1be)
- [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L142-L145) `int CUserUpdateCha::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L149–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L149-L162) `CAgentJapnaWRLogin::CAgentJapnaWRLogin( const char* szUserID, const char* szPassword, const char* szIP, int nServerGroup, int nServerNum, DWORD dwClientNum )` → [`CAgentJapnaWRLogin`](../../symbols/ed.md#sym-ed5c62c9089d679517c0d8fab19b511348262a26)
- [L164–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L164-L187) `int CAgentJapnaWRLogin::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L191–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L191-L194) `CAgentJapnaWRLogout::CAgentJapnaWRLogout( const char* szUserUUID )` → [`CAgentJapnaWRLogout`](../../symbols/98.md#sym-98065b8c83ca6e8e583fc74141a35fb5bde53a5c)
- [L196–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L196-L200) `int CAgentJapnaWRLogout::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L204-L207) `CUserLogoutSimple::CUserLogoutSimple(CString strUserID)` → [`CUserLogoutSimple`](../../symbols/43.md#sym-43a4b4097a807910c79db9da9a6d81019e584606)
- [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L209-L212) `int CUserLogoutSimple::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L216-L219) `CUserLogoutSimple2::CUserLogoutSimple2(int nUserNum)` → [`CUserLogoutSimple2`](../../symbols/be.md#sym-be63c8f69f1815b4e429b8dd6adeb4542187fec8)
- [L221–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L221-L224) `int CUserLogoutSimple2::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L228–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L228-L245) `CUserLogout::CUserLogout(const char* szUserID, int nUserNum, int nGameTime, int nChaNum, int nSvrGrp, int nSvrNum, int nTotalGameTime, int nOfflineTime )` → [`CUserLogout`](../../symbols/27.md#sym-27f9a5c7de80fd62ac6275faedbdf12239bfa67e)
- [L247–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L247-L257) `int CUserLogout::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L264–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L264-L279) `CAgentThaiUserCheck::CAgentThaiUserCheck (const char* szUserID, const char* szPasswd, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum)` → [`CAgentThaiUserCheck`](../../symbols/c8.md#sym-c80ec269fc7b11d4e803bc1f5ea001b4a859b685)
- [L281–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L281-L365) `int CAgentThaiUserCheck::Execute (CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L369–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L369-L392) `CAgentUserCheck::CAgentUserCheck( const TCHAR* szUserID, const TCHAR* szPasswd, const TCHAR* szUserIP, const TCHAR* szRandomPasswd, // Random password int nRandomNum, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider ) : m_strUserID( szUserID ) , m_strPasswd( szPasswd ) , m_strRandomPasswd( szRandomPasswd ) , m_nSvrGrp( nSvrGrp ) , m_nSvrNum( nSvrNum ) , m_dwClientNum( dwClientNum ) , m_nRandomNum( nRandomNum ) , m_dwServiceProvider( dwServiceProvider )` → [`CAgentUserCheck`](../../symbols/a3.md#sym-a3de1a25195a3151e7b8998a8733899b79fa93ce)
- [L394–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L394-L498) `int CAgentUserCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L501–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L501-L514) `CAgentDaumUserCheck::CAgentDaumUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )` → [`CAgentDaumUserCheck`](../../symbols/10.md#sym-10379772a6426284d941cd215bc239e3bafecec8)
- [L516–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L516-L591) `int CAgentDaumUserCheck::Execute( CServer *pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L603–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L603-L616) `CAgentGspUserCheck::CAgentGspUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )` → [`CAgentGspUserCheck`](../../symbols/4d.md#sym-4d163cd6ecf1d0a142384c729ddb4129c675c520)
- [L618–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L618-L706) `int CAgentGspUserCheck::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L718–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L718-L731) `CAgentTerraUserCheck::CAgentTerraUserCheck( const TCHAR* szDecodedTID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )` → [`CAgentTerraUserCheck`](../../symbols/0e.md#sym-0ea337503a8cb3409d769bbaffb019db72fdee1e)
- [L733–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L733-L807) `int CAgentTerraUserCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L811–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L811-L829) `CAgentGsUserCheck::CAgentGsUserCheck( const TCHAR* szUserID, const TCHAR* szPasswd, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider ) : m_strUserID( szUserID ) , m_strPasswd( szPasswd ) , m_nSvrGrp( nSvrGrp ) , m_nSvrNum( nSvrNum ) , m_dwClientNum( dwClientNum ) , m_dwServiceProvider( dwServiceProvider )` → [`CAgentGsUserCheck`](../../symbols/ac.md#sym-ac13bd4ad00d0a89e95fe05c5d675df5c9a533a0)
- [L831–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L831-L927) `int CAgentGsUserCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L938–950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L938-L950) `CAgentDaumPassCheck::CAgentDaumPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum )` → [`CAgentDaumPassCheck`](../../symbols/23.md#sym-235bdb98b3a7b0db29495d85d12e1c8802881da2)
- [L952–995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L952-L995) `int CAgentDaumPassCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1006–1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1006-L1018) `CAgentTerraPassCheck::CAgentTerraPassCheck( const TCHAR* szTLoginName, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum )` → [`CAgentTerraPassCheck`](../../symbols/56.md#sym-567149139d26edc2b131b84b4eed3ce847cf4a5a)
- [L1020–1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1020-L1062) `int CAgentTerraPassCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1068–1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1068-L1081) `CAgentExciteUserCheck::CAgentExciteUserCheck(const char* szUserID, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum)` → [`CAgentExciteUserCheck`](../../symbols/97.md#sym-979ddb4a3df1002796215be605c3c052e6414a13)
- [L1083–1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1083-L1148) `int CAgentExciteUserCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1154–1169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1154-L1169) `CAgentJapanUserCheck::CAgentJapanUserCheck(const char* szUserID, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, int nUserNum)` → [`CAgentJapanUserCheck`](../../symbols/5f.md#sym-5f081d71f9ec77c8b9710dfcdce1b4872d523fcd)
- [L1171–1237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1171-L1237) `int CAgentJapanUserCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1247–1261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1247-L1261) `CAgentExcitePassCheck::CAgentExcitePassCheck( const TCHAR* szExciteUserID, const TCHAR* szExciteUserID2, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum )` → [`CAgentExcitePassCheck`](../../symbols/8c.md#sym-8c2c7a97c7c49dbed219aa223f5766b26742e0b1)
- [L1263–1322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1263-L1322) `int CAgentExcitePassCheck::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1326–1332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1326-L1332) `CUserLogoutSvr::CUserLogoutSvr( int nSvrGrp, int nSvrNum ) : m_nSvrGrp( nSvrGrp ) , m_nSvrNum( nSvrNum )` → [`CUserLogoutSvr`](../../symbols/ac.md#sym-ac78c606da3bf400b4e76b2b915f6a63edb905b1)
- [L1334–1337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1334-L1337) `int CUserLogoutSvr::Execute(CServer* pServer)` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1342–1348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1342-L1348) `CUserBlock::CUserBlock( int nUserNum, int nDay ) : m_nUserNum( nUserNum ) , m_nDay( nDay )` → [`CUserBlock`](../../symbols/ff.md#sym-ff2ce11ebba8f2e1333b83886a89fa645c580cce)
- [L1350–1353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1350-L1353) `int CUserBlock::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)
- [L1355–1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1355-L1361) `CUserBlockDate::CUserBlockDate( int nUserNum, __time64_t tBlockTime ) : m_nUserNum( nUserNum)` → [`CUserBlockDate`](../../symbols/ee.md#sym-eef0f28a73b6295dec802dc3d58c62ee4dd29ca7)
- [L1363–1366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L1363-L1366) `int CUserBlockDate::Execute( CServer* pServer )` → [`Execute`](../../symbols/6e.md#sym-6ea36ce8d4940505e9a2c8fea5db868cd8b3d440)


### CAddLogServerState::CAddLogServerState — [L18–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L18-L28)

`CAddLogServerState::CAddLogServerState( int nSGNum, int nSvrNum, int nUserNum, int nUserMax ) : m_nSGNum( nSGNum ) , m_nSvrNum( nSvrNum ) , m_nUserNum( nUserNum ) , m_nUserMax( nUserMax )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CAddLogServerState::Execute — [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L30-L34)

`int CAddLogServerState::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L33) **call_expression** `COdbcManager::GetInstance()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L33) **call_expression** `COdbcManager::GetInstance()->AddLogServerState(m_nSGNum, m_nSvrNum, m_nUserNum, m_nUserMax)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L33) **return_statement** `return COdbcManager::GetInstance()->AddLogServerState(m_nSGNum, m_nSvrNum, m_nUserNum, m_nUserMax);`


### CUserChaNumDecrease::CUserChaNumDecrease — [L38–41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L38-L41)

`CUserChaNumDecrease::CUserChaNumDecrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L40) **assignment_expression** `m_nUserNum = nUserNum`


### CUserChaNumDecrease::Execute — [L43–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L43-L46)

`int CUserChaNumDecrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L45) **call_expression** `COdbcManager::GetInstance()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L45) **call_expression** `COdbcManager::GetInstance()->UserChaNumDecrease(m_nUserNum)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L45) **return_statement** `return COdbcManager::GetInstance()->UserChaNumDecrease(m_nUserNum);`


### CAgentUserChaNumDecrease::CAgentUserChaNumDecrease — [L50–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L50-L53)

`CAgentUserChaNumDecrease::CAgentUserChaNumDecrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L52) **assignment_expression** `m_nUserNum = nUserNum`


### CAgentUserChaNumDecrease::Execute — [L55–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L55-L58)

`int CAgentUserChaNumDecrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L57) **call_expression** `COdbcManager::GetInstance()`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L57) **call_expression** `COdbcManager::GetInstance()->UserChaNumDecrease(m_nUserNum)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L57) **return_statement** `return COdbcManager::GetInstance()->UserChaNumDecrease(m_nUserNum);`


### CUserTestChaNumDecrease::CUserTestChaNumDecrease — [L62–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L62-L65)

`CUserTestChaNumDecrease::CUserTestChaNumDecrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L64) **assignment_expression** `m_nUserNum = nUserNum`


### CUserTestChaNumDecrease::Execute — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L67-L70)

`int CUserTestChaNumDecrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L69) **call_expression** `COdbcManager::GetInstance()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L69) **call_expression** `COdbcManager::GetInstance()->UserTestChaNumDecrease(m_nUserNum)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L69) **return_statement** `return COdbcManager::GetInstance()->UserTestChaNumDecrease(m_nUserNum);`


### CAgentUserTestChaNumDecrease::CAgentUserTestChaNumDecrease — [L74–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L74-L77)

`CAgentUserTestChaNumDecrease::CAgentUserTestChaNumDecrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L76) **assignment_expression** `m_nUserNum = nUserNum`


### CAgentUserTestChaNumDecrease::Execute — [L79–82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L79-L82)

`int CAgentUserTestChaNumDecrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L81) **call_expression** `COdbcManager::GetInstance()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L81) **call_expression** `COdbcManager::GetInstance()->UserTestChaNumDecrease(m_nUserNum)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L81) **return_statement** `return COdbcManager::GetInstance()->UserTestChaNumDecrease(m_nUserNum);`


### CUserChaNumIncrease::CUserChaNumIncrease — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L86-L89)

`CUserChaNumIncrease::CUserChaNumIncrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L88) **assignment_expression** `m_nUserNum = nUserNum`


### CUserChaNumIncrease::Execute — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L91-L94)

`int CUserChaNumIncrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L93) **call_expression** `COdbcManager::GetInstance()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L93) **call_expression** `COdbcManager::GetInstance()->UserChaNumIncrease(m_nUserNum)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L93) **return_statement** `return COdbcManager::GetInstance()->UserChaNumIncrease(m_nUserNum);`


### CAgentUserChaNumIncrease::CAgentUserChaNumIncrease — [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L98-L101)

`CAgentUserChaNumIncrease::CAgentUserChaNumIncrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L100) **assignment_expression** `m_nUserNum = nUserNum`


### CAgentUserChaNumIncrease::Execute — [L103–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L103-L106)

`int CAgentUserChaNumIncrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L105) **call_expression** `COdbcManager::GetInstance()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L105) **call_expression** `COdbcManager::GetInstance()->UserChaNumIncrease(m_nUserNum)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L105) **return_statement** `return COdbcManager::GetInstance()->UserChaNumIncrease(m_nUserNum);`


### CUserTestChaNumIncrease::CUserTestChaNumIncrease — [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L111-L114)

`CUserTestChaNumIncrease::CUserTestChaNumIncrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L113) **assignment_expression** `m_nUserNum = nUserNum`


### CUserTestChaNumIncrease::Execute — [L116–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L116-L119)

`int CUserTestChaNumIncrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L118) **call_expression** `COdbcManager::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L118) **call_expression** `COdbcManager::GetInstance()->UserTestChaNumIncrease(m_nUserNum)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L118) **return_statement** `return COdbcManager::GetInstance()->UserTestChaNumIncrease(m_nUserNum);`


### CAgentUserTestChaNumIncrease::CAgentUserTestChaNumIncrease — [L123–126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L123-L126)

`CAgentUserTestChaNumIncrease::CAgentUserTestChaNumIncrease(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L125) **assignment_expression** `m_nUserNum = nUserNum`


### CAgentUserTestChaNumIncrease::Execute — [L128–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L128-L131)

`int CAgentUserTestChaNumIncrease::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L130) **call_expression** `COdbcManager::GetInstance()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L130) **call_expression** `COdbcManager::GetInstance()->UserTestChaNumIncrease(m_nUserNum)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L130) **return_statement** `return COdbcManager::GetInstance()->UserTestChaNumIncrease(m_nUserNum);`


### CUserUpdateCha::CUserUpdateCha — [L135–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L135-L140)

`CUserUpdateCha::CUserUpdateCha(int nUserNum, const char* szCharName)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L137) **assignment_expression** `m_nUserNum = nUserNum`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L138) **assignment_expression** `m_strCharName = szCharName`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L139) **call_expression** `_T("<string>")`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L139) **call_expression** `m_strCharName.Trim(_T("<string>"))`


### CUserUpdateCha::Execute — [L142–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L142-L145)

`int CUserUpdateCha::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L144) **call_expression** `COdbcManager::GetInstance()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L144) **call_expression** `COdbcManager::GetInstance()->UserUpdateCha(m_nUserNum, m_strCharName.GetString())`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L144) **call_expression** `m_strCharName.GetString()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L144) **return_statement** `return COdbcManager::GetInstance()->UserUpdateCha(m_nUserNum, m_strCharName.GetString());`


### CAgentJapnaWRLogin::CAgentJapnaWRLogin — [L149–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L149-L162)

`CAgentJapnaWRLogin::CAgentJapnaWRLogin( const char* szUserID, const char* szPassword, const char* szIP, int nServerGroup, int nServerNum, DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L156) **assignment_expression** `m_strUserID = szUserID`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L157) **assignment_expression** `m_strPassword = szPassword`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L158) **assignment_expression** `m_strIP = szIP`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L159) **assignment_expression** `m_nServerGroup = nServerGroup`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L160) **assignment_expression** `m_nServerNum = nServerNum`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L161) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentJapnaWRLogin::Execute — [L164–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L164-L187)

`int CAgentJapnaWRLogin::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L166) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L166) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L168) **binary_expression** `pTemp == NULL`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L168) **if_statement** `if (pTemp == NULL)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L168) **return_statement** `return NET_ERROR;`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L170) **call_expression** `CWhiteRock::GetInstance()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L170) **call_expression** `CWhiteRock::GetInstance()->SendLoginXML( m_strUserID, m_strPassword, m_strIP )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L170) **init_declarator** `nResult = CWhiteRock::GetInstance()->SendLoginXML( m_strUserID, m_strPassword, m_strIP )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L172) **binary_expression** `HTTP_STATUS_OK != nResult`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L172) **if_statement** `if ( HTTP_STATUS_OK != nResult )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L175) **call_expression** `pTemp->JapanWRFailed( m_dwClientNum, nResult )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L179) **call_expression** `CWhiteRock::GetInstance()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L179) **call_expression** `CWhiteRock::GetInstance()->GetUUID()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L179) **init_declarator** `& strUUID = CWhiteRock::GetInstance()->GetUUID()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L180) **call_expression** `CWhiteRock::GetInstance()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L180) **call_expression** `CWhiteRock::GetInstance()->GetUserNum()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L180) **init_declarator** `nUserNum = CWhiteRock::GetInstance()->GetUserNum()`
- [L182–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L182-L183) **call_expression** `pTemp->JapanWRSuccess( m_dwClientNum, m_strUserID, m_nServerGroup, m_nServerNum, strUUID, nUserNum )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L186) **return_statement** `return NET_OK;`


### CAgentJapnaWRLogout::CAgentJapnaWRLogout — [L191–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L191-L194)

`CAgentJapnaWRLogout::CAgentJapnaWRLogout( const char* szUserUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L193) **assignment_expression** `m_strUserUUID = szUserUUID`


### CAgentJapnaWRLogout::Execute — [L196–200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L196-L200)

`int CAgentJapnaWRLogout::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L198) **call_expression** `CWhiteRock::GetInstance()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L198) **call_expression** `CWhiteRock::GetInstance()->SendLogoutXML( m_strUserUUID )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L199) **return_statement** `return NET_OK;`


### CUserLogoutSimple::CUserLogoutSimple — [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L204-L207)

`CUserLogoutSimple::CUserLogoutSimple(CString strUserID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L206) **assignment_expression** `m_strUserID = strUserID`


### CUserLogoutSimple::Execute — [L209–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L209-L212)

`int CUserLogoutSimple::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L211) **call_expression** `COdbcManager::GetInstance()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L211) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple(m_strUserID)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L211) **return_statement** `return COdbcManager::GetInstance()->UserLogoutSimple(m_strUserID);`


### CUserLogoutSimple2::CUserLogoutSimple2 — [L216–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L216-L219)

`CUserLogoutSimple2::CUserLogoutSimple2(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L218) **assignment_expression** `m_nUserNum = nUserNum`


### CUserLogoutSimple2::Execute — [L221–224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L221-L224)

`int CUserLogoutSimple2::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L223) **call_expression** `COdbcManager::GetInstance()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L223) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple2(m_nUserNum)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L223) **return_statement** `return COdbcManager::GetInstance()->UserLogoutSimple2(m_nUserNum);`


### CUserLogout::CUserLogout — [L228–245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L228-L245)

`CUserLogout::CUserLogout(const char* szUserID, int nUserNum, int nGameTime, int nChaNum, int nSvrGrp, int nSvrNum, int nTotalGameTime, int nOfflineTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L237) **assignment_expression** `m_strUserID = szUserID`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L238) **assignment_expression** `m_nUserNum = nUserNum`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L239) **assignment_expression** `m_nGameTime = nGameTime`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L240) **assignment_expression** `m_nChaNum = nChaNum`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L241) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L242) **assignment_expression** `m_nSvrNum = nSvrNum`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L243) **assignment_expression** `m_nTotalGameTime = nTotalGameTime`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L244) **assignment_expression** `m_nOfflineTime = nOfflineTime`


### CUserLogout::Execute — [L247–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L247-L257)

`int CUserLogout::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L249) **call_expression** `COdbcManager::GetInstance()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L249) **call_expression** `m_strUserID.GetString()`
- [L249–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L249-L256) **call_expression** `COdbcManager::GetInstance()->UserLogout(m_strUserID.GetString(), m_nUserNum, m_nGameTime, m_nChaNum, m_nSvrGrp, m_nSvrNum, m_nTotalGameTime, m_nOfflineTime )`
- [L249–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L249-L256) **return_statement** `return COdbcManager::GetInstance()->UserLogout(m_strUserID.GetString(), m_nUserNum, m_nGameTime, m_nChaNum, m_nSvrGrp, m_nSvrNum, m_nTotalGameTime, m_nOfflineTime );`


### CAgentThaiUserCheck::CAgentThaiUserCheck — [L264–279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L264-L279)

`CAgentThaiUserCheck::CAgentThaiUserCheck (const char* szUserID, const char* szPasswd, const char* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L272) **assignment_expression** `m_dwClient = dwClient`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L273) **assignment_expression** `m_strUserID = szUserID`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L274) **assignment_expression** `m_strPasswd = szPasswd`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L275) **assignment_expression** `m_strUserIP = szUserIP`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L276) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L277) **assignment_expression** `m_nSvrNum = nSvrNum`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L278) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentThaiUserCheck::Execute — [L281–365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L281-L365)

`int CAgentThaiUserCheck::Execute (CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L283) **binary_expression** `pServer == NULL`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L283) **if_statement** `if (pServer == NULL)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L283) **return_statement** `return NET_ERROR;`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L285) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L285) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L287) **init_declarator** `nRetCode = 0`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L288) **call_expression** `COdbcManager::GetInstance()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L288) **call_expression** `m_strUserID.GetString()`
- [L288–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L288-L292) **call_expression** `COdbcManager::GetInstance()->ThaiUserCheck( m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L288–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L288-L292) **init_declarator** `nResult = COdbcManager::GetInstance()->ThaiUserCheck( m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L289) **call_expression** `m_strPasswd.GetString()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L290) **call_expression** `m_strUserIP.GetString()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L293) **call_expression** `COdbcManager::GetInstance()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L293) **call_expression** `COdbcManager::GetInstance()->ThaiUserClassCheck( m_strUserIP.GetString() )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L293) **call_expression** `m_strUserIP.GetString()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L293) **init_declarator** `nResult1 = COdbcManager::GetInstance()->ThaiUserClassCheck( m_strUserIP.GetString() )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L297) **assignment_expression** `NetMsgFB.nmg.nType = NET_MSG_LOGIN_FB`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L298) **assignment_expression** `NetMsgFB.nClient = m_dwClientNum`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L300) **binary_expression** `MAX_IP_LENGTH+1`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L300) **call_expression** `StringCchCopy (NetMsgFB.szIp, MAX_IP_LENGTH+1, m_strUserIP.GetString())`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L300) **call_expression** `m_strUserIP.GetString()`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L301) **binary_expression** `USR_ID_LENGTH+1`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L301) **call_expression** `StringCchCopy (NetMsgFB.szUserid, USR_ID_LENGTH+1, m_strUserID.GetString())`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L301) **call_expression** `m_strUserID.GetString()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L303) **assignment_expression** `NetMsgFB.nThaiCC_Class = nResult1`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L305) **switch_statement** `switch (nResult)`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L307) **case_statement** `case DB_ERROR`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L308) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L309) **break_statement** `break;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L310) **case_statement** `case 0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L311) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L312) **break_statement** `break;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L313) **case_statement** `case 1`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L314) **case_statement** `case 2`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L315) **case_statement** `case 3`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L317) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->ThaiGetUserInfo( m_strUserID.GetString(), &NetMsgFB )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L317) **call_expression** `COdbcManager::GetInstance()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L317) **call_expression** `COdbcManager::GetInstance()->ThaiGetUserInfo( m_strUserID.GetString(), &NetMsgFB )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L317) **call_expression** `m_strUserID.GetString()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L318) **binary_expression** `nRetCode == DB_ERROR`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L318) **if_statement** `if (nRetCode == DB_ERROR) // 가져오기 실패`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L320) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L322) **call_expression** `COdbcManager::GetInstance()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L322) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple (m_strUserID.GetString())`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L322) **call_expression** `m_strUserID.GetString()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L325) **call_expression** `CConsoleMessage::GetInstance()`
- [L325–326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L325-L326) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L326) **call_expression** `_T("<string>")`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L330) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_OK`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L332) **break_statement** `break;`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L333) **case_statement** `case 4`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L334) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L335) **break_statement** `break;`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L336) **case_statement** `case 5`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L337) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_DUP`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L338) **break_statement** `break;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L339) **case_statement** `case 6`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L340) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L341) **break_statement** `break;`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L342) **case_statement** `case 7`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L343) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_THAI_UNDER18_3HOUR`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L344) **break_statement** `break;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L345) **case_statement** `case 8`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L346) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_THAI_UNDER18_TIME`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L347) **break_statement** `break;`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L348) **case_statement** `case 9`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L349) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_THAI_OVER18_TIME`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L350) **break_statement** `break;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L351) **case_statement** `default`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L352) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L353) **break_statement** `break;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L356) **case_statement** `case 30`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L357) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L358) **call_expression** `CConsoleMessage::GetInstance()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L358) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L359) **break_statement** `break;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L362) **call_expression** `pTemp->ThaiMsgLogInBack( &NetMsgFB )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L364) **return_statement** `return NET_OK;`


### CAgentUserCheck::CAgentUserCheck — [L369–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L369-L392)

`CAgentUserCheck::CAgentUserCheck( const TCHAR* szUserID, const TCHAR* szPasswd, const TCHAR* szUserIP, const TCHAR* szRandomPasswd, // Random password int nRandomNum, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider ) : m_strUserID( szUserID ) , m_strPasswd( szPasswd ) , m_strRandomPasswd( szRandomPasswd ) , m_nSvrGrp( nSvrGrp ) , m_nSvrNum( nSvrNum ) , m_dwClientNum( dwClientNum ) , m_nRandomNum( nRandomNum ) , m_dwServiceProvider( dwServiceProvider )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L390) **assignment_expression** `m_dwClient = dwClient`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L391) **assignment_expression** `m_strUserIP = szUserIP`


### CAgentUserCheck::Execute — [L394–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L394-L498)

`int CAgentUserCheck::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L396) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L396) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L398) **binary_expression** `pTemp == NULL`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L398) **if_statement** `if (pTemp == NULL)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L398) **return_statement** `return NET_ERROR;`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L400) **init_declarator** `nRetCode = 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L401) **call_expression** `COdbcManager::GetInstance()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L401) **call_expression** `m_strUserID.GetString()`
- [L401–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L401-L407) **call_expression** `COdbcManager::GetInstance()->UserCheck(m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_strRandomPasswd.GetString(), m_nRandomNum, m_nSvrGrp, m_nSvrNum)`
- [L401–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L401-L407) **init_declarator** `nResult = COdbcManager::GetInstance()->UserCheck(m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_strRandomPasswd.GetString(), m_nRandomNum, m_nSvrGrp, m_nSvrNum)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L402) **call_expression** `m_strPasswd.GetString()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L403) **call_expression** `m_strUserIP.GetString()`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L404) **call_expression** `m_strRandomPasswd.GetString()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L411) **assignment_expression** `NetMsgFB.nmg.nType = NET_MSG_LOGIN_FB`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L412) **assignment_expression** `NetMsgFB.nClient = m_dwClientNum`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L414) **binary_expression** `MAX_IP_LENGTH+1`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L414) **call_expression** `StringCchCopy(NetMsgFB.szIp, MAX_IP_LENGTH+1, m_strUserIP.GetString())`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L414) **call_expression** `m_strUserIP.GetString()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L415) **binary_expression** `USR_ID_LENGTH+1`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L415) **call_expression** `StringCchCopy(NetMsgFB.szUserid, USR_ID_LENGTH+1, m_strUserID.GetString())`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L415) **call_expression** `m_strUserID.GetString()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L421) **switch_statement** `switch (nResult)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L423) **case_statement** `case DB_ERROR`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L424) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L425) **call_expression** `CConsoleMessage::GetInstance()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L425) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L426) **break_statement** `break;`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L427) **case_statement** `case 0`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L428) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L429) **call_expression** `CConsoleMessage::GetInstance()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L429) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L430) **break_statement** `break;`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L431) **case_statement** `case 1`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L432) **case_statement** `case 2`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L433) **case_statement** `case 3`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L435) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L435) **call_expression** `COdbcManager::GetInstance()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L435) **call_expression** `COdbcManager::GetInstance()->GetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L435) **call_expression** `m_strUserID.GetString()`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L436) **binary_expression** `nRetCode == DB_ERROR`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L436) **if_statement** `if (nRetCode == DB_ERROR) // 가져오기 실패`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L438) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L440) **call_expression** `COdbcManager::GetInstance()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L440) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple (m_strUserID.GetString())`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L440) **call_expression** `m_strUserID.GetString()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L443) **call_expression** `CConsoleMessage::GetInstance()`
- [L443–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L443-L444) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L444) **call_expression** `_T("<string>")`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L448) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_OK`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L450) **break_statement** `break;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L451) **case_statement** `case 4`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L452) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L453) **call_expression** `CConsoleMessage::GetInstance()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L453) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L454) **break_statement** `break;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L455) **case_statement** `case 5`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L457) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L457) **call_expression** `COdbcManager::GetInstance()`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L457) **call_expression** `COdbcManager::GetInstance()->GetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L457) **call_expression** `m_strUserID.GetString()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L458) **binary_expression** `nRetCode == DB_ERROR`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L458) **if_statement** `if (nRetCode == DB_ERROR) // 가져오기 실패`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L460) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L462) **call_expression** `COdbcManager::GetInstance()`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L462) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple (m_strUserID.GetString())`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L462) **call_expression** `m_strUserID.GetString()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L464) **call_expression** `CConsoleMessage::GetInstance()`
- [L464–465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L464-L465) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L465) **call_expression** `_T("<string>")`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L467) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_DUP`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L468) **call_expression** `CConsoleMessage::GetInstance()`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L468) **call_expression** `_T("<string>")`
- [L468–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L468-L469) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult, m_dwClientNum, m_strUserID.GetString(), m_strUserIP.GetString() )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L469) **call_expression** `m_strUserID.GetString()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L469) **call_expression** `m_strUserIP.GetString()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L471) **break_statement** `break;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L472) **case_statement** `case 6`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L473) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L474) **call_expression** `CConsoleMessage::GetInstance()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L474) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L475) **break_statement** `break;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L476) **case_statement** `case 7`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L477) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_RANDOM_PASS`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L478) **call_expression** `CConsoleMessage::GetInstance()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L478) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L479) **break_statement** `break;`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L480) **case_statement** `default`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L481) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L482) **call_expression** `CConsoleMessage::GetInstance()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L482) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L483) **break_statement** `break;`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L486) **case_statement** `case 30`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L487) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L488) **call_expression** `CConsoleMessage::GetInstance()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L488) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L489) **break_statement** `break;`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L492) **binary_expression** `m_dwServiceProvider == SP_CHINA`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L492) **if_statement** `if (m_dwServiceProvider == SP_CHINA)`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L493) **call_expression** `pTemp->ChinaMsgLoginBack( &NetMsgFB )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L495) **call_expression** `pTemp->MsgLogInBack( &NetMsgFB )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L497) **return_statement** `return NET_OK;`


### CAgentDaumUserCheck::CAgentDaumUserCheck — [L501–514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L501-L514)

`CAgentDaumUserCheck::CAgentDaumUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L509) **assignment_expression** `m_strUUID = szUUID`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L510) **assignment_expression** `m_strUserIP = szUserIP`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L511) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L512) **assignment_expression** `m_nSvrNum = nSvrNum`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L513) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentDaumUserCheck::Execute — [L516–591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L516-L591)

`int CAgentDaumUserCheck::Execute( CServer *pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L518) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L518) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L520) **binary_expression** `pTemp == NULL`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L520) **if_statement** `if (pTemp == NULL)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L520) **return_statement** `return NET_ERROR;`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L522) **binary_expression** `DAUM_MAX_GID_LENGTH+1`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L522) **init_declarator** `szKorUserID[DAUM_MAX_GID_LENGTH+1] = {0}`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L524) **call_expression** `COdbcManager::GetInstance()`
- [L524–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L524-L529) **call_expression** `COdbcManager::GetInstance()->DaumUserCheck( szKorUserID, m_strUUID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L524–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L524-L529) **init_declarator** `nResult = COdbcManager::GetInstance()->DaumUserCheck( szKorUserID, m_strUUID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L526) **call_expression** `m_strUUID.GetString()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L527) **call_expression** `m_strUserIP.GetString()`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L532) **assignment_expression** `nlfd2.nmg.nType = DAUM_NET_MSG_LOGIN_FB`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L533) **assignment_expression** `nlfd2.nClient = m_dwClientNum`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L535) **binary_expression** `DAUM_MAX_GID_LENGTH+1`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L535) **call_expression** `::StringCchCopy(nlfd2.szDaumGID, DAUM_MAX_GID_LENGTH+1, szKorUserID)`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L536) **binary_expression** `MAX_IP_LENGTH+1`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L536) **call_expression** `::StringCchCopy(nlfd2.szIp, MAX_IP_LENGTH+1, m_strUserIP.GetString())`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L536) **call_expression** `m_strUserIP.GetString()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L537) **call_expression** `::StringCchCopy( nlfd2.szUUID, UUID_STR_LENGTH, m_strUUID.GetString() )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L537) **call_expression** `m_strUUID.GetString()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L539) **switch_statement** `switch (nResult)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L541) **case_statement** `case DB_ERROR`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L542) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L543) **call_expression** `CConsoleMessage::GetInstance()`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L543) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L544) **break_statement** `break;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L545) **case_statement** `case 0`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L546) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L547) **call_expression** `CConsoleMessage::GetInstance()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L547) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L548) **break_statement** `break;`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L549) **case_statement** `case 1`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L550) **case_statement** `case 2`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L551) **case_statement** `case 3`
- [L553](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L553) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_OK`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L554) **call_expression** `COdbcManager::GetInstance()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L554) **call_expression** `COdbcManager::GetInstance()->DaumGetUserInfo(szKorUserID, &nlfd2)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L555) **break_statement** `break;`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L556) **case_statement** `case 4`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L557) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L558) **call_expression** `CConsoleMessage::GetInstance()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L558) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L559) **break_statement** `break;`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L560) **case_statement** `case 5`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L561) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_DUP`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L562) **call_expression** `CConsoleMessage::GetInstance()`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L562) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L563) **break_statement** `break;`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L564) **case_statement** `case 6`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L565) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L566) **call_expression** `CConsoleMessage::GetInstance()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L566) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L567) **break_statement** `break;`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L568) **case_statement** `case 20`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L569) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_EXPIRED`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L570) **call_expression** `CConsoleMessage::GetInstance()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L570) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L571) **break_statement** `break;`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L572) **case_statement** `case 21`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L573) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_UID_ERR`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L574) **call_expression** `CConsoleMessage::GetInstance()`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L574) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L575) **break_statement** `break;`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L576) **case_statement** `case 7`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L577) **case_statement** `default`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L578) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L579) **call_expression** `CConsoleMessage::GetInstance()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L579) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L580) **break_statement** `break;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L583) **case_statement** `case 30`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L584) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L585) **call_expression** `CConsoleMessage::GetInstance()`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L585) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L586) **break_statement** `break;`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L589) **call_expression** `pTemp->DaumMsgLoginBack(&nlfd2)`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L590) **return_statement** `return NET_OK;`


### CAgentGspUserCheck::CAgentGspUserCheck — [L603–616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L603-L616)

`CAgentGspUserCheck::CAgentGspUserCheck( const TCHAR* szUUID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L611) **assignment_expression** `m_strUUID = szUUID`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L612) **assignment_expression** `m_strUserIP = szUserIP`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L613) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L614) **assignment_expression** `m_nSvrNum = nSvrNum`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L615) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentGspUserCheck::Execute — [L618–706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L618-L706)

`int CAgentGspUserCheck::Execute( CServer* pServer )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L620) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L620) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L622) **binary_expression** `pTemp == NULL`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L622) **if_statement** `if (pTemp == NULL)`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L622) **return_statement** `return NET_ERROR;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L624) **init_declarator** `szGspUserID[GSP_USERID] = {0}`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L626) **call_expression** `COdbcManager::GetInstance()`
- [L626–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L626-L631) **call_expression** `COdbcManager::GetInstance()->GspUserCheck( szGspUserID, m_strUUID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L626–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L626-L631) **init_declarator** `nResult = COdbcManager::GetInstance()->GspUserCheck( szGspUserID, m_strUUID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L628) **call_expression** `m_strUUID.GetString()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L629) **call_expression** `m_strUserIP.GetString()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L635) **assignment_expression** `nlfd2.nmg.nType = GSP_NET_MSG_LOGIN_FB`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L636) **assignment_expression** `nlfd2.nClient = m_dwClientNum`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L638) **call_expression** `StringCchCopy( nlfd2.szGspUserID, GSP_USERID, szGspUserID )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L639) **call_expression** `StringCchCopy( nlfd2.szIp, GSP_USERIP, m_strUserIP.GetString() )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L639) **call_expression** `m_strUserIP.GetString()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L640) **call_expression** `StringCchCopy( nlfd2.szUUID, UUID_STR_LENGTH, m_strUUID.GetString() )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L640) **call_expression** `m_strUUID.GetString()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L642) **switch_statement** `switch (nResult)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L652) **case_statement** `case 0`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L653) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L654) **call_expression** `CConsoleMessage::GetInstance()`
- [L654–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L654-L656) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nResult )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L655) **call_expression** `_T("<string>")`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L657) **break_statement** `break;`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L658) **case_statement** `case 1`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L659) **case_statement** `case 2`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L660) **case_statement** `case 3`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L662) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_OK`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L663) **call_expression** `COdbcManager::GetInstance()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L663) **call_expression** `COdbcManager::GetInstance()->GspGetUserInfo( szGspUserID, &nlfd2 )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L664) **break_statement** `break;`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L665) **case_statement** `case 4`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L666) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L667) **call_expression** `CConsoleMessage::GetInstance()`
- [L667–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L667-L669) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nResult )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L668) **call_expression** `_T("<string>")`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L670) **break_statement** `break;`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L671) **case_statement** `case 5`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L672) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_DUP`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L673) **call_expression** `CConsoleMessage::GetInstance()`
- [L673–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L673-L675) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nResult )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L674) **call_expression** `_T("<string>")`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L676) **break_statement** `break;`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L677) **case_statement** `case 6`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L678) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L679) **call_expression** `CConsoleMessage::GetInstance()`
- [L679–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L679-L681) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nResult )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L680) **call_expression** `_T("<string>")`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L682) **break_statement** `break;`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L683) **case_statement** `case DB_ERROR`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L684) **case_statement** `case GSP_ALLOW_TIME_ERROR`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L685) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_EXPIRED`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L686) **call_expression** `CConsoleMessage::GetInstance()`
- [L686–688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L686-L688) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nResult )`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L687) **call_expression** `_T("<string>")`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L689) **break_statement** `break;`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L690) **case_statement** `case 7`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L691) **case_statement** `default`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L692) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L693) **call_expression** `CConsoleMessage::GetInstance()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L693) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L693) **call_expression** `_T("<string>")`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L694) **break_statement** `break;`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L697) **case_statement** `case 30`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L698) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L699) **call_expression** `CConsoleMessage::GetInstance()`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L699) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L700) **break_statement** `break;`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L703) **call_expression** `pTemp->GspMsgLoginBack(&nlfd2)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L705) **return_statement** `return NET_OK;`


### CAgentTerraUserCheck::CAgentTerraUserCheck — [L718–731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L718-L731)

`CAgentTerraUserCheck::CAgentTerraUserCheck( const TCHAR* szDecodedTID, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L726) **assignment_expression** `m_strDecodedTID = szDecodedTID`
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L727) **assignment_expression** `m_strUserIP = szUserIP`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L728) **assignment_expression** `m_nSvrGrp = nSvrGrp`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L729) **assignment_expression** `m_nSvrNum = nSvrNum`
- [L730](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L730) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentTerraUserCheck::Execute — [L733–807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L733-L807)

`int CAgentTerraUserCheck::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L735) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L735) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L737) **binary_expression** `pTemp == NULL`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L737) **if_statement** `if (pTemp == NULL)`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L737) **return_statement** `return NET_ERROR;`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L739) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L739) **init_declarator** `szTLoginName[TERRA_TLOGIN_NAME+1] = {0}`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L741) **call_expression** `COdbcManager::GetInstance()`
- [L741–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L741-L745) **call_expression** `COdbcManager::GetInstance()->TerraUserCheck(szTLoginName, m_strDecodedTID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum)`
- [L741–745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L741-L745) **init_declarator** `nResult = COdbcManager::GetInstance()->TerraUserCheck(szTLoginName, m_strDecodedTID.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L742) **call_expression** `m_strDecodedTID.GetString()`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L743) **call_expression** `m_strUserIP.GetString()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L746) **call_expression** `COdbcManager::GetInstance()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L746) **call_expression** `COdbcManager::GetInstance()->MyUserClassCheck( m_strUserIP.GetString() )`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L746) **call_expression** `m_strUserIP.GetString()`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L746) **init_declarator** `nResult1 = COdbcManager::GetInstance()->MyUserClassCheck( m_strUserIP.GetString() )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L750) **assignment_expression** `nlfd2.nmg.nType = TERRA_NET_MSG_LOGIN_FB`
- [L751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L751) **assignment_expression** `nlfd2.nClient = m_dwClientNum`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L753) **binary_expression** `TERRA_TLOGIN_NAME+1`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L753) **call_expression** `StringCchCopy(nlfd2.szTerraTLoginName, TERRA_TLOGIN_NAME+1, szTLoginName)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L754) **binary_expression** `TERRA_TID_DECODE+1`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L754) **call_expression** `StringCchCopy(nlfd2.szTerraDecodedTID, TERRA_TID_DECODE+1, m_strDecodedTID.GetString())`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L754) **call_expression** `m_strDecodedTID.GetString()`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L755) **binary_expression** `MAX_IP_LENGTH+1`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L755) **call_expression** `StringCchCopy(nlfd2.szIp, MAX_IP_LENGTH+1, m_strUserIP.GetString())`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L755) **call_expression** `m_strUserIP.GetString()`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L757) **assignment_expression** `nlfd2.nMyCC_Class = nResult1`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L759) **switch_statement** `switch (nResult)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L761) **case_statement** `case DB_ERROR`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L762) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L763) **call_expression** `CConsoleMessage::GetInstance()`
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L763) **call_expression** `_T("<string>")`
- [L763–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L763-L764) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult, m_dwClientNum, szTLoginName, m_strUserIP.GetString() )`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L764) **call_expression** `m_strUserIP.GetString()`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L765) **break_statement** `break;`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L766) **case_statement** `case 0`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L767) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L768) **call_expression** `CConsoleMessage::GetInstance()`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L768) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L768) **call_expression** `_T("<string>")`
- [L769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L769) **break_statement** `break;`
- [L770](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L770) **case_statement** `case 1`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L771) **case_statement** `case 2`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L772) **case_statement** `case 3`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L774) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_OK`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L775) **call_expression** `COdbcManager::GetInstance()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L775) **call_expression** `COdbcManager::GetInstance()->TerraGetUserInfo(szTLoginName, &nlfd2)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L776) **break_statement** `break;`
- [L777](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L777) **case_statement** `case 4`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L778) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L779) **call_expression** `CConsoleMessage::GetInstance()`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L779) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L779) **call_expression** `_T("<string>")`
- [L780](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L780) **break_statement** `break;`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L781) **case_statement** `case 5`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L782) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_DUP`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L783) **call_expression** `COdbcManager::GetInstance()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L783) **call_expression** `COdbcManager::GetInstance()->TerraGetUserInfo(szTLoginName, &nlfd2)`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L784) **call_expression** `CConsoleMessage::GetInstance()`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L784) **call_expression** `_T("<string>")`
- [L784–785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L784-L785) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult, m_dwClientNum, szTLoginName, m_strUserIP.GetString() )`
- [L785](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L785) **call_expression** `m_strUserIP.GetString()`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L786) **break_statement** `break;`
- [L787](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L787) **case_statement** `case 6`
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L788) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L789) **call_expression** `CConsoleMessage::GetInstance()`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L789) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L789) **call_expression** `_T("<string>")`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L790) **break_statement** `break;`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L791) **case_statement** `case 7`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L792) **case_statement** `default`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L793) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L794) **call_expression** `CConsoleMessage::GetInstance()`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L794) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L794) **call_expression** `_T("<string>")`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L795) **break_statement** `break;`
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L798) **case_statement** `case 30`
- [L799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L799) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L800) **call_expression** `CConsoleMessage::GetInstance()`
- [L800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L800) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L801) **break_statement** `break;`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L804) **call_expression** `pTemp->TerraMsgLoginBack(&nlfd2)`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L806) **return_statement** `return NET_OK;`


### CAgentGsUserCheck::CAgentGsUserCheck — [L811–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L811-L829)

`CAgentGsUserCheck::CAgentGsUserCheck( const TCHAR* szUserID, const TCHAR* szPasswd, const TCHAR* szUserIP, int nSvrGrp, int nSvrNum, DWORD dwClient, DWORD dwClientNum, DWORD dwServiceProvider ) : m_strUserID( szUserID ) , m_strPasswd( szPasswd ) , m_nSvrGrp( nSvrGrp ) , m_nSvrNum( nSvrNum ) , m_dwClientNum( dwClientNum ) , m_dwServiceProvider( dwServiceProvider )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L827) **assignment_expression** `m_dwClient = dwClient`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L828) **assignment_expression** `m_strUserIP = szUserIP`


### CAgentGsUserCheck::Execute — [L831–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L831-L927)

`int CAgentGsUserCheck::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L833) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L833) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L835) **binary_expression** `pTemp == NULL`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L835) **if_statement** `if (pTemp == NULL)`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L835) **return_statement** `return NET_ERROR;`
- [L837](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L837) **init_declarator** `nRetCode = 0`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L838) **call_expression** `COdbcManager::GetInstance()`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L838) **call_expression** `m_strUserID.GetString()`
- [L838–842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L838-L842) **call_expression** `COdbcManager::GetInstance()->GsUserCheck(m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum)`
- [L838–842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L838-L842) **init_declarator** `nResult = COdbcManager::GetInstance()->GsUserCheck(m_strUserID.GetString(), m_strPasswd.GetString(), m_strUserIP.GetString(), m_nSvrGrp, m_nSvrNum)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L839) **call_expression** `m_strPasswd.GetString()`
- [L840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L840) **call_expression** `m_strUserIP.GetString()`
- [L846](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L846) **assignment_expression** `NetMsgFB.nmg.nType = NET_MSG_LOGIN_FB`
- [L847](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L847) **assignment_expression** `NetMsgFB.nClient = m_dwClientNum`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L849) **binary_expression** `MAX_IP_LENGTH+1`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L849) **call_expression** `StringCchCopy(NetMsgFB.szIp, MAX_IP_LENGTH+1, m_strUserIP.GetString())`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L849) **call_expression** `m_strUserIP.GetString()`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L850) **binary_expression** `USR_ID_LENGTH+1`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L850) **call_expression** `StringCchCopy(NetMsgFB.szUserid, USR_ID_LENGTH+1, m_strUserID.GetString())`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L850) **call_expression** `m_strUserID.GetString()`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L853) **switch_statement** `switch (nResult)`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L855) **case_statement** `case DB_ERROR`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L856) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L857) **call_expression** `CConsoleMessage::GetInstance()`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L857) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L858) **break_statement** `break;`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L859) **case_statement** `case 0`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L860) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_INCORRECT`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L861) **call_expression** `CConsoleMessage::GetInstance()`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L861) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L862) **break_statement** `break;`
- [L863](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L863) **case_statement** `case 1`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L864) **case_statement** `case 2`
- [L865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L865) **case_statement** `case 3`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L867) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GsGetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L867) **call_expression** `COdbcManager::GetInstance()`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L867) **call_expression** `COdbcManager::GetInstance()->GsGetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L867) **call_expression** `m_strUserID.GetString()`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L868) **binary_expression** `nRetCode == DB_ERROR`
- [L868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L868) **if_statement** `if (nRetCode == DB_ERROR) // 가져오기 실패`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L870) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L872) **call_expression** `COdbcManager::GetInstance()`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L872) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple (m_strUserID.GetString())`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L872) **call_expression** `m_strUserID.GetString()`
- [L875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L875) **call_expression** `CConsoleMessage::GetInstance()`
- [L875–876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L875-L876) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L876) **call_expression** `_T("<string>")`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L880) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_OK`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L882) **break_statement** `break;`
- [L883](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L883) **case_statement** `case 4`
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L884) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_IP_BAN`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L885) **call_expression** `CConsoleMessage::GetInstance()`
- [L885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L885) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L886) **break_statement** `break;`
- [L887](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L887) **case_statement** `case 5`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L889) **assignment_expression** `nRetCode = COdbcManager::GetInstance()->GsGetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L889) **call_expression** `COdbcManager::GetInstance()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L889) **call_expression** `COdbcManager::GetInstance()->GsGetUserInfo(m_strUserID.GetString(), &NetMsgFB)`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L889) **call_expression** `m_strUserID.GetString()`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L890) **binary_expression** `nRetCode == DB_ERROR`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L890) **if_statement** `if (nRetCode == DB_ERROR) // 가져오기 실패`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L892) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_SYSTEM`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L894) **call_expression** `COdbcManager::GetInstance()`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L894) **call_expression** `COdbcManager::GetInstance()->UserLogoutSimple (m_strUserID.GetString())`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L894) **call_expression** `m_strUserID.GetString()`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L896) **call_expression** `CConsoleMessage::GetInstance()`
- [L896–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L896-L897) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L897) **call_expression** `_T("<string>")`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L899) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_DUP`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L900) **call_expression** `CConsoleMessage::GetInstance()`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L900) **call_expression** `_T("<string>")`
- [L900–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L900-L901) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult, m_dwClientNum, m_strUserID.GetString(), m_strUserIP.GetString() )`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L901) **call_expression** `m_strUserID.GetString()`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L901) **call_expression** `m_strUserIP.GetString()`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L903) **break_statement** `break;`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L904) **case_statement** `case 6`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L905) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_BLOCK`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L906) **call_expression** `CConsoleMessage::GetInstance()`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L906) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L907) **break_statement** `break;`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L908) **case_statement** `case 7`
- [L909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L909) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_RANDOM_PASS`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L910) **call_expression** `CConsoleMessage::GetInstance()`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L910) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L911) **break_statement** `break;`
- [L912](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L912) **case_statement** `default`
- [L913](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L913) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L914) **call_expression** `CConsoleMessage::GetInstance()`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L914) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L915) **break_statement** `break;`
- [L918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L918) **case_statement** `case 30`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L919) **assignment_expression** `NetMsgFB.nResult = EM_LOGIN_FB_SUB_REQUIRETIME`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L920) **call_expression** `CConsoleMessage::GetInstance()`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L920) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nResult)`
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L921) **break_statement** `break;`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L924) **call_expression** `pTemp->GsMsgLoginBack( &NetMsgFB )`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L926) **return_statement** `return NET_OK;`


### CAgentDaumPassCheck::CAgentDaumPassCheck — [L938–950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L938-L950)

`CAgentDaumPassCheck::CAgentDaumPassCheck( const TCHAR* szDaumGID, const TCHAR* szUserPass, int nCheckFlag, DWORD dwClient, DWORD dwClientNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L946) **assignment_expression** `m_strDaumGID = szDaumGID`
- [L947](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L947) **assignment_expression** `m_strUserPass = szUserPass`
- [L948](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L948) **assignment_expression** `m_nCheckFlag = nCheckFlag`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L949) **assignment_expression** `m_dwClientNum = dwClientNum`


### CAgentDaumPassCheck::Execute — [L952–995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L952-L995)

`int CAgentDaumPassCheck::Execute(CServer* pServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L954) **call_expression** `reinterpret_cast<CAgentServer*> (pServer)`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L954) **init_declarator** `* pTemp = reinterpret_cast<CAgentServer*> (pServer)`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L956) **binary_expression** `pTemp == NULL`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L956) **if_statement** `if( pTemp == NULL )`
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L956) **return_statement** `return NET_ERROR;`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L958) **call_expression** `COdbcManager::GetInstance()`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L958) **call_expression** `m_strDaumGID.GetString()`
- [L958–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L958-L960) **call_expression** `COdbcManager::GetInstance()->DaumUserPassCheck( m_strDaumGID.GetString(), m_strUserPass.GetString(), m_nCheckFlag)`
- [L958–960](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L958-L960) **init_declarator** `nResult = COdbcManager::GetInstance()->DaumUserPassCheck( m_strDaumGID.GetString(), m_strUserPass.GetString(), m_nCheckFlag)`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L959) **call_expression** `m_strUserPass.GetString()`
- [L966](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L966) **assignment_expression** `nlfd2.nClient = m_dwClientNum`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L967) **binary_expression** `DAUM_MAX_GID_LENGTH+1`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L967) **call_expression** `StringCchCopy( nlfd2.szDaumGID, DAUM_MAX_GID_LENGTH+1, m_strDaumGID.GetString() )`
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L967) **call_expression** `m_strDaumGID.GetString()`
- [L969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L969) **switch_statement** `switch(nResult)`
- [L971](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L971) **case_statement** `case DB_ERROR`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L972) **assignment_expression** `nlfd2.nResult = DB_ERROR`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L973) **call_expression** `CConsoleMessage::GetInstance()`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L973) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L973) **call_expression** `_T("<string>")`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L974) **break_statement** `break;`
- [L975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L975) **case_statement** `case 0`
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L977) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_OK`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L978) **break_statement** `break;`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L979) **case_statement** `case 1`
- [L980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L980) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_FAIL`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L981) **call_expression** `CConsoleMessage::GetInstance()`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L981) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L981](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L981) **call_expression** `_T("<string>")`
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L982) **break_statement** `break;`
- [L983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L983) **case_statement** `case 2`
- [L984](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L984) **assignment_expression** `nlfd2.nResult = EM_LOGIN_FB_SUB_PASS_OK`
- [L985](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L985) **break_statement** `break;`
- [L986](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L986) **case_statement** `default`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L987) **assignment_expression** `nlfd2.nResult = DB_ERROR`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L988) **call_expression** `CConsoleMessage::GetInstance()`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L988) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nResult)`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L988) **call_expression** `_T("<string>")`
- [L989](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbActionUser.cpp#L989) **break_statement** `break;`
