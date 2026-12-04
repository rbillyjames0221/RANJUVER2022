# RanSource/Lib_Network/s_CClientManager.cpp — part 1

[Back to file index](s_CClientManager.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L15) `s_CClientManager.h` — relative-exact: [RanSource/Lib_Network/s_CClientManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L16) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L17) `GLGaeaServer.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)


## Types, fields, declarations, enumerators and macros
- [L20–21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L20-L21) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L19) `#ifdef _DEBUG`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L20) `#define new DEBUG_NEW`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L21) `#endif`


## Function list
- [L23–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L23-L63) `CClientManager::CClientManager( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer) : m_pClient(NULL) , m_nMaxClient(nMaxClient) , m_hIOServer(hIOServer) //, m_pSendIOCP(NULL) //, m_pRecvIOCP(NULL) , m_pSendIOCP(pSendIOCP) , m_pRecvIOCP(pRecvIOCP) , m_dwInPacketCount(0) //< 수신된 총 패킷 갯수 , m_dwInPacketSize(0) //< 수신된 총 패킷 사이즈 , m_dwOutPacketCount(0) //< 송신한 총 패킷 갯수 , m_dwOutPacketSize(0) //< 송신한 총 패킷 사이즈 , m_dwOutCompressCount(0) //< 송신한 총 압축 패킷 갯수 , m_dwOutCompressSize(0) //< 송신한 총 압축 패킷 크기 , m_wClientIPMax(0) //iplimit , m_llDenyNum(0) //iplimit` → [`CClientManager`](../../symbols/ea.md#sym-ea941ac808291368b5398fd6f76ad12983b69ffc)
- [L65–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L65-L84) `CClientManager::~CClientManager()` → [`~CClientManager`](../../symbols/5b.md#sym-5bc304b9ec01a737b579b42223dc87f241aa8eea)
- [L86–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L86-L95) `CRYPT_KEY CClientManager::GetNewCryptKey()` → [`GetNewCryptKey`](../../symbols/d3.md#sym-d3f02d8943101dd9bdf167773148b08b109dea8c)
- [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L97-L100) `bool CClientManager::IsAccountPass (DWORD dwClient) // 계정 인증(login) 통과하였는지 점검.` → [`IsAccountPass`](../../symbols/11.md#sym-1170544aa92547da3a34d868643a453f64e0929b)
- [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L102-L105) `void CClientManager::SetAccountPass (DWORD dwClient, bool bPASS) // 계정 인증(login) 통과 설정.` → [`SetAccountPass`](../../symbols/41.md#sym-414c74dd407020a300d72b8d747697f6512bf57a)
- [L108–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L108-L113) `CRYPT_KEY CClientManager::GetCryptKey(DWORD dwClient)` → [`GetCryptKey`](../../symbols/b6.md#sym-b604a1ca896a6827a01c2913a0d8ed4dfeb977f3)
- [L115–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L115-L120) `void CClientManager::SetCryptKey(DWORD dwClient, CRYPT_KEY ck)` → [`SetCryptKey`](../../symbols/0b.md#sym-0b4c9bacfa198c5393f876199969fe2e92c08173)
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L122-L125) `void CClientManager::ResetUserID(DWORD dwClient)` → [`ResetUserID`](../../symbols/0b.md#sym-0b5895091eb09f4178e374325f0f67173837702a)
- [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L127-L131) `bool CClientManager::IsOnline(DWORD dwClient)` → [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485)
- [L133–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L133-L137) `bool CClientManager::IsOffline(DWORD dwClient)` → [`IsOffline`](../../symbols/17.md#sym-17cb4fc2c5334d0d0e2be9bed416469605ef37d6)
- [L141–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L141-L162) `int CClientManager::GetFreeClientID(int nType)` → [`GetFreeClientID`](../../symbols/66.md#sym-66582adc78f33acda0fca66ffeadd161dbed5382)
- [L166–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L166-L202) `void CClientManager::ConnectIPCheck(char *pszIP)` → [`ConnectIPCheck`](../../symbols/09.md#sym-098a789a7455461a1f2aaeb833f31b8d3c63dcec)
- [L206–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L206-L230) `void CClientManager::ResetPreSleepCID()` → [`ResetPreSleepCID`](../../symbols/98.md#sym-98c5fbefa9986ffb2e34b944ac6466f5c99357d0)
- [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L232-L235) `int CClientManager::GetMaxClient()` → [`GetMaxClient`](../../symbols/4b.md#sym-4b834d6a5964470fa5c629ea16d86771a3e160a2)
- [L239–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L239-L268) `int CClientManager::SetAcceptedClient(DWORD dwClient, SOCKET sSocket)` → [`SetAcceptedClient`](../../symbols/53.md#sym-53adb24a9f4fd89db5ecb64c542657aa8a6847b3)
- [L270–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L270-L280) `void CClientManager::CloseAllClient()` → [`CloseAllClient`](../../symbols/9d.md#sym-9d0a1538973e1716fb6d61086632af74a315d5fc)
- [L307–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L307-L329) `int CClientManager::CloseClient(DWORD dwClient, bool bOnlineCheck)` → [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2)
- [L331–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L331-L346) `int CClientManager::ReleaseClientID( DWORD dwClient )` → [`ReleaseClientID`](../../symbols/04.md#sym-04a2671b23b01ff58405c8559bdc53dfb077e7f6)
- [L348–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L348-L353) `void CClientManager::Reset(DWORD dwClient)` → [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L356–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L356-L359) `int CClientManager::GetCurrentClientNumber(void)` → [`GetCurrentClientNumber`](../../symbols/85.md#sym-856c8f04f3d78d23002e9d8a36f7443522bbb0f0)
- [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L361-L364) `int CClientManager::GetNetMode(DWORD dwClient)` → [`GetNetMode`](../../symbols/cb.md#sym-cbf391e380d35250ec2b34555f84357d31342fac)
- [L366–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L366-L369) `void CClientManager::SetNetMode(DWORD dwClient, int nMode)` → [`SetNetMode`](../../symbols/0d.md#sym-0d39a51b52daa6560383b3acb73b26eeca952a10)
- [L371–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L371-L374) `char* CClientManager::GetClientIP(DWORD dwClient)` → [`GetClientIP`](../../symbols/26.md#sym-26595b18e5ce68b67297ea2233e227d878fc774d)
- [L376–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L376-L379) `USHORT CClientManager::GetClientPort(DWORD dwClient)` → [`GetClientPort`](../../symbols/2a.md#sym-2aa173b3ce4abe0aca3b12168daa80eb9cd199b1)
- [L381–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L381-L390) `int CClientManager::addRcvMsg(DWORD dwClient, void* pMsg, DWORD dwSize)` → [`addRcvMsg`](../../symbols/71.md#sym-71b75baeb165d41475713cab379f69ad763ca9f8)
- [L392–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L392-L396) `void* CClientManager::getRcvMsg(DWORD dwClient,bool bClient)` → [`getRcvMsg`](../../symbols/93.md#sym-930d8bcfd0e91d0ffbd86cbb4a2ee236b348b26d)
- [L399–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L399-L402) `void CClientManager::ResetRcvBuffer(DWORD dwClient)` → [`ResetRcvBuffer`](../../symbols/0a.md#sym-0a2213b2080a9b34203735b7548db1a142599584)
- [L404–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L404-L407) `SOCKET CClientManager::GetSocket(DWORD dwClient)` → [`GetSocket`](../../symbols/6f.md#sym-6f7bcf0e4686065d2be5e681908c4396cc310789)
- [L409–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L409-L412) `void CClientManager::CloseSocket(DWORD dwClient)` → [`CloseSocket`](../../symbols/da.md#sym-da9338c0dd61294b29e0898ad92d0d2faaa486d4)
- [L414–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L414-L428) `void CClientManager::SendClientFinal()` → [`SendClientFinal`](../../symbols/82.md#sym-82131b7808ad06fb61cab30ffe551598f43250ba)
- [L430–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L430-L480) `int CClientManager::SendClient(DWORD dwClient, LPVOID pBuffer)` → [`SendClient`](../../symbols/97.md#sym-97a09109a9f0dd60ee7ec7a57a29a782cbf9338d)
- [L482–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L482-L520) `int CClientManager::SendClient2(DWORD dwClient, LPVOID pBuffer)` → [`SendClient2`](../../symbols/4d.md#sym-4d502f804b12ea0d9568f386df0a2c114099a25a)
- [L522–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L522-L578) `int CClientManager::SendClient2( DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize )` → [`SendClient2`](../../symbols/4d.md#sym-4d502f804b12ea0d9568f386df0a2c114099a25a)
- [L581–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L581-L584) `DWORD CClientManager::GetSlotAgentClient(DWORD dwClient)` → [`GetSlotAgentClient`](../../symbols/ee.md#sym-ee93007486965e932de1ee422f3fe910c2088b57)
- [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L587-L590) `DWORD CClientManager::GetSlotAgentField (DWORD dwClient)` → [`GetSlotAgentField`](../../symbols/b1.md#sym-b167a4e40c7f8381b289cd5a2f7afa1c1673e698)
- [L593–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L593-L596) `DWORD CClientManager::GetSlotFieldAgent (DWORD dwClient)` → [`GetSlotFieldAgent`](../../symbols/87.md#sym-87b30d1b3c48ae0f21ec27da96ef9209c4d9cc58)
- [L599–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L599-L602) `DWORD CClientManager::GetSlotFieldClient(DWORD dwClient)` → [`GetSlotFieldClient`](../../symbols/13.md#sym-13f81fe4b1cada9e3b164bd948e58d9038fda4e3)
- [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L605-L608) `void CClientManager::SetSlotAgentClient(DWORD dwClient, DWORD dwSlot)` → [`SetSlotAgentClient`](../../symbols/9b.md#sym-9bafcfbaf242b30fe166bca9eb00de6bd3a58f4e)
- [L611–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L611-L614) `void CClientManager::SetSlotAgentField (DWORD dwClient, DWORD dwSlot)` → [`SetSlotAgentField`](../../symbols/67.md#sym-671bcb150dc0b572c820ac06e2adf23fd00d5171)
- [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L617-L620) `void CClientManager::SetSlotFieldAgent (DWORD dwClient, DWORD dwSlot)` → [`SetSlotFieldAgent`](../../symbols/16.md#sym-162ad88743cc2ff75fb111fdc1ca25f596957d31)
- [L623–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L623-L626) `void CClientManager::SetSlotFieldClient(DWORD dwClient, DWORD dwSlot)` → [`SetSlotFieldClient`](../../symbols/0f.md#sym-0ffe0d22f29701906da4dd4fee7ce2e887af94a2)
- [L628–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L628-L631) `void CClientManager::SetSlotType(DWORD dwClient, DWORD dwType)` → [`SetSlotType`](../../symbols/f9.md#sym-f952ade7357a32f6f6b8b9ebf4faf3d2cd381c5e)
- [L633–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L633-L636) `bool CClientManager::IsClientSlot(DWORD dwClient)` → [`IsClientSlot`](../../symbols/39.md#sym-39ace996a8a1c3f8d1ccf7ad79b0ccc9c1524213)
- [L638–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L638-L641) `bool CClientManager::IsAgentSlot(DWORD dwClient)` → [`IsAgentSlot`](../../symbols/5a.md#sym-5a3068bce71513b67922c180b758c028c10a657d)
- [L643–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L643-L646) `bool CClientManager::IsFieldSlot(DWORD dwClient)` → [`IsFieldSlot`](../../symbols/63.md#sym-63b918323b96b827f8eb457fa2a1c4e5dd624b80)
- [L648–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L648-L651) `DWORD CClientManager::GetSlotType(DWORD dwClient)` → [`GetSlotType`](../../symbols/23.md#sym-23e63c821467a6ddd54b643f35e12854282ab9d3)
- [L653–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L653-L656) `void CClientManager::ResetHeartBeat(DWORD dwClient)` → [`ResetHeartBeat`](../../symbols/48.md#sym-48cc32f7ef88de9c0aa9a38a66a5cd2d1ce5f192)
- [L658–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L658-L661) `void CClientManager::SetHeartBeat(DWORD dwClient)` → [`SetHeartBeat`](../../symbols/58.md#sym-588a051f28f16cef69ad5602fdb2d3befbff09e3)
- [L663–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L663-L666) `bool CClientManager::CheckHeartBeat(DWORD dwClient)` → [`CheckHeartBeat`](../../symbols/fb.md#sym-fbe46b1a4d956416793cf33eeb9962490c27836e)
- [L668–671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L668-L671) `void CClientManager::GspSetUserID( DWORD dwClient, const TCHAR* szGspUserID )` → [`GspSetUserID`](../../symbols/94.md#sym-94fda459d3e0211a16a093bb30f61e690776062f)
- [L673–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L673-L676) `TCHAR* CClientManager::GspGetUserID( DWORD dwClient )` → [`GspGetUserID`](../../symbols/c7.md#sym-c7ce5a4704848c8684455ef7b471f28e8615da9a)
- [L678–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L678-L681) `void CClientManager::SetUserID( DWORD dwClient, const TCHAR* szUserID )` → [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926)
- [L683–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L683-L686) `TCHAR* CClientManager::GetUserID( DWORD dwClient )` → [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b)
- [L688–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L688-L691) `void CClientManager::SetUserNum(DWORD dwClient, INT nUserNum)` → [`SetUserNum`](../../symbols/f0.md#sym-f06728d043366cf4899073df8ff8e44a623e717e)
- [L693–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L693-L696) `void CClientManager::SetLoginTime(DWORD dwClient)` → [`SetLoginTime`](../../symbols/67.md#sym-671c0e88865098ec5e3af38691b7b5fbf9187a4a)
- [L698–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L698-L701) `void CClientManager::SetGaeaID(DWORD dwClient, DWORD dwGaeaID)` → [`SetGaeaID`](../../symbols/43.md#sym-43bca1a4004c0b6930ae16f925bde6670fa5a450)
- [L731–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L731-L737) `INT CClientManager::GetLoginTime(DWORD dwClient)` → [`GetLoginTime`](../../symbols/fd.md#sym-fdf7d41b65f67b10a1001c92adc3dc4b7605e857)
- [L739–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L739-L742) `CTime CClientManager::GetLoginTimeEx(DWORD dwClient)` → [`GetLoginTimeEx`](../../symbols/eb.md#sym-eb2e644f878fe806656be49a42d6ca501ecaf079)
- [L744–751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L744-L751) `int CClientManager::GetUserNum(DWORD dwClient)` → [`GetUserNum`](../../symbols/aa.md#sym-aa039c4716176987c555fed0453f86dd42528c6f)
- [L753–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L753-L756) `DWORD CClientManager::GetGaeaID(DWORD dwClient)` → [`GetGaeaID`](../../symbols/db.md#sym-dbd60313d02a743bf7156599e5688ad42a4ecdf4)
- [L762–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L762-L774) `bool CClientManager::IsGaming(DWORD dwClient)` → [`IsGaming`](../../symbols/b8.md#sym-b89805be999f9ee12189e6b31f7a5e6132066264)
- [L776–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L776-L779) `void CClientManager::SetChaNum(DWORD dwClient, int nChaNum)` → [`SetChaNum`](../../symbols/f2.md#sym-f2970be315bc6d3007a397ee672b6c7106717fd9)
- [L781–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L781-L784) `int CClientManager::GetChaNum(DWORD dwClient)` → [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610)
- [L786–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L786-L789) `void CClientManager::SetUserType(DWORD dwClient, int nType)` → [`SetUserType`](../../symbols/79.md#sym-796814ecbe954257c76fb88e21129d6e15cbe361)
- [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L791-L794) `int CClientManager::GetUserType(DWORD dwClient)` → [`GetUserType`](../../symbols/20.md#sym-201847a81519233e50b60b4a68802d4d5ff085e2)
- [L796–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L796-L799) `void CClientManager::SetChaRemain(DWORD dwClient, WORD wChaNum)` → [`SetChaRemain`](../../symbols/2f.md#sym-2f14e6705a2706c51b8e3d8865d5e453b19799e3)
- [L801–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L801-L804) `void CClientManager::SetChaTestRemain(DWORD dwClient, WORD wChaNum)` → [`SetChaTestRemain`](../../symbols/78.md#sym-786c7b5e6dda5f4e550bf2add50f80f885d78c10)
- [L806–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L806-L809) `WORD CClientManager::GetChaRemain(DWORD dwClient)` → [`GetChaRemain`](../../symbols/73.md#sym-73a04daa9ba75d03f5238445a2195f25fe5d5fc6)
- [L811–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L811-L814) `WORD CClientManager::GetChaTestRemain(DWORD dwClient)` → [`GetChaTestRemain`](../../symbols/b4.md#sym-b43841eaa6b285ac34c15826a2ac9a151ad395e7)
- [L816–819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L816-L819) `__time64_t CClientManager::GetPremiumDate(DWORD dwClient)` → [`GetPremiumDate`](../../symbols/88.md#sym-88820c98eaf1a691e400212135e0b4c91c562cf2)
- [L821–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L821-L824) `void CClientManager::SetPremiumDate(DWORD dwClient, __time64_t tTime)` → [`SetPremiumDate`](../../symbols/08.md#sym-086381124afde22ed983620e47a34c091c48fa16)
- [L826–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L826-L829) `__time64_t CClientManager::GetChatBlockDate(DWORD dwClient)` → [`GetChatBlockDate`](../../symbols/24.md#sym-24486fa3fe43ea56cbc37341f5720be39a92dc1f)
- [L831–834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L831-L834) `void CClientManager::SetChatBlockDate(DWORD dwClient, __time64_t tTime)` → [`SetChatBlockDate`](../../symbols/8a.md#sym-8a97df9c70cfbe44bd6b26e6279a149b8f2b78d8)
- [L836–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L836-L839) `void CClientManager::SetChannel(DWORD dwClient, int nChannel)` → [`SetChannel`](../../symbols/5d.md#sym-5d460d6641fd3e53a8bb834e5f4d31a26dff0bea)
- [L841–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L841-L844) `int CClientManager::GetChannel(DWORD dwClient)` → [`GetChannel`](../../symbols/9c.md#sym-9c4fab34e14762e3a359b7f2e8e07ccc9d4bccba)
- [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L847-L850) `bool CClientManager::nProtectSetAuthQuery(DWORD dwClient)` → [`nProtectSetAuthQuery`](../../symbols/e4.md#sym-e4bed36211a52291a377b501a8bae5fbf80ce521)
- [L853–856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L853-L856) `GG_AUTH_DATA CClientManager::nProtectGetAuthQuery(DWORD dwClient)` → [`nProtectGetAuthQuery`](../../symbols/d4.md#sym-d4d62d189afbd50982a6aff3e686e68656b88ce7)
- [L859–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L859-L862) `GG_AUTH_DATA CClientManager::nProtectGetAuthAnswer( DWORD dwClient )` → [`nProtectGetAuthAnswer`](../../symbols/38.md#sym-3835b06c0fb624ba337f81dd9f51d61d19a94df5)
- [L865–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L865-L868) `void CClientManager::nProtectSetAuthAnswer(DWORD dwClient, GG_AUTH_DATA& ggad)` → [`nProtectSetAuthAnswer`](../../symbols/dc.md#sym-dc5ed56a76a05d7a0f85fa6852cb6b0fb5a0ba83)
- [L871–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L871-L874) `DWORD CClientManager::nProtectCheckAuthAnswer(DWORD dwClient)` → [`nProtectCheckAuthAnswer`](../../symbols/7c.md#sym-7ce9188fc265c3fb88a991212caf8926f5cd87ba)
- [L877–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L877-L880) `void CClientManager::nProtectResetAuth(DWORD dwClient)` → [`nProtectResetAuth`](../../symbols/8d.md#sym-8d0d2ca528340b2fd9e074120191918497f5af1f)
- [L882–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L882-L885) `void CClientManager::SetRandomPassNumber(DWORD dwClient, int nNumber)` → [`SetRandomPassNumber`](../../symbols/60.md#sym-60b2b926a0059d8b0ad7e4594384a634ffd9f042)
- [L887–890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L887-L890) `int CClientManager::GetRandomPassNumber(DWORD dwClient)` → [`GetRandomPassNumber`](../../symbols/b0.md#sym-b0f4bebeb8aaefd07bb965d1b12fcbb3afe292b4)
- [L892–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L892-L902) `LPPER_IO_OPERATION_DATA CClientManager::GetFreeOverIO(int nType)` → [`GetFreeOverIO`](../../symbols/c4.md#sym-c4bb8c0befc3bdb8388ca4d9a217faf08b2020c0)
- [L904–916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L904-L916) `void CClientManager::ReleaseOperationData(PER_IO_OPERATION_DATA* pData)` → [`ReleaseOperationData`](../../symbols/88.md#sym-88973e7015c00751c981cec92503d5f31753a95e)
- [L919–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L919-L927) `void CClientManager::resetPacketCount()` → [`resetPacketCount`](../../symbols/93.md#sym-930f3f6c4ef4c086c600aaacb6d3781be0ebf7da)
- [L930–933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L930-L933) `void CClientManager::SetExtremeCreateM( DWORD dwClient, int nExtremeM )` → [`SetExtremeCreateM`](../../symbols/99.md#sym-9930c04583b9ce760b65b47e5d442927801957d8)
- [L936–939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L936-L939) `void CClientManager::SetExtremeCreateW( DWORD dwClient, int nExtremeW )` → [`SetExtremeCreateW`](../../symbols/0e.md#sym-0e328de2955ee40536c302acd89f853ddd4c6379)
- [L942–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L942-L945) `int CClientManager::GetExtremeM( DWORD dwClient )` → [`GetExtremeM`](../../symbols/df.md#sym-df424daa14cf81e3079c96acf5a0fadd1add6761)
- [L948–951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L948-L951) `int CClientManager::GetExtremeW( DWORD dwClient )` → [`GetExtremeW`](../../symbols/f9.md#sym-f9bbcbf7dbfeb6fadfcc53cab830ee3590b6aa52)
- [L954–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L954-L957) `void CClientManager::SetExtremeCheckM( DWORD dwClient, int nExtremeCheckM )` → [`SetExtremeCheckM`](../../symbols/fa.md#sym-fa45a0785aeb4162ea70d5545f556a5990c9b5bf)
- [L960–963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L960-L963) `void CClientManager::SetExtremeCheckW( DWORD dwClient, int nExtremeCheckW )` → [`SetExtremeCheckW`](../../symbols/2a.md#sym-2a8152f0e2fbe1db374784b2f0053cd656e6ced4)
- [L966–969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L966-L969) `int CClientManager::GetExtremeCheckM( DWORD dwClient )` → [`GetExtremeCheckM`](../../symbols/fe.md#sym-fea6572897fecd0779f153cc6ea5240e85aba831)
- [L972–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L972-L975) `int CClientManager::GetExtremeCheckW( DWORD dwClient )` → [`GetExtremeCheckW`](../../symbols/8b.md#sym-8b73d89b9d58bf2d38ae03cc285abb90bf1d674a)
- [L980–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L980-L983) `void CClientManager::SetExtremeCreateDBM( DWORD dwClient, int nExtremeDBM )` → [`SetExtremeCreateDBM`](../../symbols/b6.md#sym-b6e54b4ff54135862a7162224e778cd281cd124f)
- [L986–990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L986-L990) `void CClientManager::SetExtremeCreateDBW( DWORD dwClient, int nExtremeDBW )` → [`SetExtremeCreateDBW`](../../symbols/94.md#sym-94d6830fe778c97072fb1fe0dee05d8e9d5fdd8f)
- [L993–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L993-L996) `int CClientManager::GetExtremeDBM(DWORD dwClient)` → [`GetExtremeDBM`](../../symbols/72.md#sym-72e74b07726c40b34de150ed3653f55e079843f2)
- [L999–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L999-L1002) `int CClientManager::GetExtremeDBW(DWORD dwClient)` → [`GetExtremeDBW`](../../symbols/02.md#sym-020cf6e88d14ab91a1673cd9d63e3fc7947c80b1)
- [L1029–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1029-L1032) `void CClientManager::SetThaiClass( DWORD dwClient, int nThaiCC_Class )` → [`SetThaiClass`](../../symbols/51.md#sym-51dac901b7f38b27460b517e012df965758548b1)
- [L1035–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1035-L1038) `int CClientManager::GetThaiClass( DWORD dwClient )` → [`GetThaiClass`](../../symbols/b8.md#sym-b8e3ddf91468de6ae87ca5a9e81e0847d9201dfe)
- [L1042–1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1042-L1045) `void CClientManager::SetMyClass( DWORD dwClient, int nMyCC_Class )` → [`SetMyClass`](../../symbols/f8.md#sym-f89b9ff13ca281e13eed028565d982f43280c088)
- [L1048–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1048-L1051) `int CClientManager::GetMyClass( DWORD dwClient )` → [`GetMyClass`](../../symbols/3b.md#sym-3bb683a86ace643605479047f935cd85f110edab)
- [L1054–1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1054-L1057) `void CClientManager::SetChinaGameTime( DWORD dwClient, int nChinaGameTime )` → [`SetChinaGameTime`](../../symbols/01.md#sym-01a6fb8dec94f65a7ff2a8c37216fe403364e8d2)
- [L1060–1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1060-L1063) `int CClientManager::GetChinaGameTime( DWORD dwClient )` → [`GetChinaGameTime`](../../symbols/dd.md#sym-dd137673049e4c5185dfb0840e4746f59e814b91)
- [L1066–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1066-L1069) `void CClientManager::SetChinaOfflineTime( DWORD dwClient, int nChinaOfflineTime )` → [`SetChinaOfflineTime`](../../symbols/70.md#sym-70549997a7128221757fd6f834b90b248b68fb02)
- [L1072–1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1072-L1075) `int CClientManager::GetChinaOfflineTime( DWORD dwClient )` → [`GetChinaOfflineTime`](../../symbols/37.md#sym-37605a2563a078334580f9079565f26a24dc61f4)
- [L1078–1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1078-L1081) `void CClientManager::SetLastLoginDate( DWORD dwClient, __time64_t tTime )` → [`SetLastLoginDate`](../../symbols/ba.md#sym-ba205bf4dfbde7b64ad469c0fcc524b9998eb36c)
- [L1083–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1083-L1086) `__time64_t CClientManager::GetLastLoginDate( DWORD dwClient )` → [`GetLastLoginDate`](../../symbols/99.md#sym-99976a073fc2d1742b5584d70e4c4f64ea1fcabb)
- [L1089–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1089-L1092) `void CClientManager::SetChinaUserAge( DWORD dwClient, int nChinaUserAge )` → [`SetChinaUserAge`](../../symbols/51.md#sym-51b62edbcd56c74153fd30121e007439081b05f0)
- [L1095–1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1095-L1098) `int CClientManager::GetChinaUserAge( DWORD dwClient )` → [`GetChinaUserAge`](../../symbols/f7.md#sym-f7487040a1824800a4618415d4b2d92c3fb4ea01)
- [L1100–1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1100-L1103) `void CClientManager::SetVTGameTime( DWORD dwClient, int nVTGameTime )` → [`SetVTGameTime`](../../symbols/04.md#sym-04a64c21a2a57bf92b06f12f6f790efecebca89d)
- [L1106–1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1106-L1109) `int CClientManager::GetVTGameTime( DWORD dwClient )` → [`GetVTGameTime`](../../symbols/05.md#sym-05a7c58a0c14f2ac0584d0c7629b1aeb98dde73f)
- [L1203–1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1203-L1212) `void CClientManager::IPSetClientMax( WORD _wMAX )` → [`IPSetClientMax`](../../symbols/03.md#sym-03e4d204fa2bd8562f288df00fc020ebdfba23e7)
- [L1214–1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1214-L1229) `BOOL CClientManager::IPAllowConnect( SOCKET _s )` → [`IPAllowConnect`](../../symbols/b1.md#sym-b1fbca172275d2eb97af8d6b5f37272af52b4929)
- [L1231–1265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1231-L1265) `BOOL CClientManager::IPAllowConnect( std::string _strIP )` → [`IPAllowConnect`](../../symbols/b1.md#sym-b1fbca172275d2eb97af8d6b5f37272af52b4929)
- [L1267–1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1267-L1294) `void CClientManager::IPAddClient( std::string _strIP, DWORD _dwClientID )` → [`IPAddClient`](../../symbols/53.md#sym-53e48a621ea4f32b122fc4a980525bcdc1fc7b82)
- [L1296–1323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1296-L1323) `void CClientManager::IPRemoveClient( std::string _strIP, DWORD _dwClientID )` → [`IPRemoveClient`](../../symbols/f6.md#sym-f649edc90e59b6efe412daa178610c96b7a11a19)
- [L1325–1344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1325-L1344) `void CClientManager::IPRemove( std::string _strIP )` → [`IPRemove`](../../symbols/8b.md#sym-8bb0a213998f6b81c577fe365eabdcc950fa257a)
- [L1346–1361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1346-L1361) `BOOL CClientManager::IPExcluded( std::string _strIP )` → [`IPExcluded`](../../symbols/35.md#sym-3534edee6f97338fa3c6ec332fc71cec7ae68a7d)
- [L1363–1375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1363-L1375) `void CClientManager::IPDoCheck( std::string _strIP )` → [`IPDoCheck`](../../symbols/cb.md#sym-cbe3d08b2f54a458331811dbb8ce0b00101b28a3)
- [L1377–1396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1377-L1396) `void CClientManager::IPAddExcluded( std::string _strIP )` → [`IPAddExcluded`](../../symbols/74.md#sym-7408ac305a855f1b6a89ceb54e5bdf689c9787eb)
- [L1398–1412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1398-L1412) `void CClientManager::IPRemoveExcluded( std::string _strIP )` → [`IPRemoveExcluded`](../../symbols/0e.md#sym-0ea6016b22c24c4b1e6c7af8f35f3acd7b61b330)
- [L1414–1417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1414-L1417) `DWORD CClientManager::IPGetCount()` → [`IPGetCount`](../../symbols/b8.md#sym-b8cbed5ef3d04ea868b54b4e0134d6b64735a66c)
- [L1419–1434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1419-L1434) `DWORD CClientManager::IPGetTotalClient()` → [`IPGetTotalClient`](../../symbols/c8.md#sym-c8871c8a8215d4cd7d9b68a010bde5e954d8e3ff)
- [L1436–1439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1436-L1439) `DWORD CClientManager::IPGetExcludedCount()` → [`IPGetExcludedCount`](../../symbols/84.md#sym-84d18d0dc1bc08dc4cb068f14dfb3adb20c84455)
- [L1441–1448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1441-L1448) `void CClientManager::IPClear()` → [`IPClear`](../../symbols/0c.md#sym-0cdfa7ce3171b7e095f4b2e545003df60e584f4d)
- [L1450–1453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1450-L1453) `ULONGLONG CClientManager::IPGetDenyNum()` → [`IPGetDenyNum`](../../symbols/da.md#sym-da47a1edf2501e0632d755c9cdeab817eea728d0)


### CClientManager::CClientManager — [L23–63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L23-L63)

`CClientManager::CClientManager( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer) : m_pClient(NULL) , m_nMaxClient(nMaxClient) , m_hIOServer(hIOServer) //, m_pSendIOCP(NULL) //, m_pRecvIOCP(NULL) , m_pSendIOCP(pSendIOCP) , m_pRecvIOCP(pRecvIOCP) , m_dwInPacketCount(0) //< 수신된 총 패킷 갯수 , m_dwInPacketSize(0) //< 수신된 총 패킷 사이즈 , m_dwOutPacketCount(0) //< 송신한 총 패킷 갯수 , m_dwOutPacketSize(0) //< 송신한 총 패킷 사이즈 , m_dwOutCompressCount(0) //< 송신한 총 압축 패킷 갯수 , m_dwOutCompressSize(0) //< 송신한 총 압축 패킷 크기 , m_wClientIPMax(0) //iplimit , m_llDenyNum(0) //iplimit`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L47) **call_expression** `srand((unsigned) time(NULL))`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L47) **call_expression** `time(NULL)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L47) **cast_expression** `(unsigned) time(NULL)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L48) **assignment_expression** `m_pClient = new CNetUser[m_nMaxClient]`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L48) **new_expression** `new CNetUser[m_nMaxClient]`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L50) **binary_expression** `i<m_nMaxClient`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L50) **for_statement** `for ( int i=NET_RESERVED_SLOT; i<m_nMaxClient; ++i )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L50) **init_declarator** `i=NET_RESERVED_SLOT`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L50) **update_expression** `++i`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L52) **call_expression** `m_deqSleepCID.push_back(i)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L53) **assignment_expression** `m_mapSleepCID[i] = TRUE`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L56) **call_expression** `m_vecSleepCID.reserve( m_nMaxClient )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L58) **call_expression** `m_vecConnectIP.clear()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L61) **call_expression** `m_mapClientIP.clear()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L62) **call_expression** `m_setExcludeIP.clear()`


### CClientManager::~CClientManager — [L65–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L65-L84)

`CClientManager::~CClientManager()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L70) **binary_expression** `m_pClient != NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L70) **if_statement** `if ( m_pClient != NULL )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L72) **call_expression** `LockOn()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L73) **call_expression** `SAFE_DELETE_ARRAY(m_pClient)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L74) **call_expression** `LockOff()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L82) **call_expression** `m_mapClientIP.clear()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L83) **call_expression** `m_setExcludeIP.clear()`


### CClientManager::GetNewCryptKey — [L86–95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L86-L95)

`CRYPT_KEY CClientManager::GetNewCryptKey()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L92) **assignment_expression** `ck.nKeyDirection = 1`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L93) **assignment_expression** `ck.nKey = 1`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L94) **return_statement** `return ck;`


### CClientManager::IsAccountPass — [L97–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L97-L100)

`bool CClientManager::IsAccountPass (DWORD dwClient) // 계정 인증(login) 통과하였는지 점검.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L99) **call_expression** `m_pClient[dwClient].IsAccountPass()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L99) **return_statement** `return m_pClient[dwClient].IsAccountPass();`


### CClientManager::SetAccountPass — [L102–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L102-L105)

`void CClientManager::SetAccountPass (DWORD dwClient, bool bPASS) // 계정 인증(login) 통과 설정.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L104) **call_expression** `m_pClient[dwClient].SetAccountPass(bPASS)`


### CClientManager::GetCryptKey — [L108–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L108-L113)

`CRYPT_KEY CClientManager::GetCryptKey(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L112) **call_expression** `m_pClient[dwClient].GetCryptKey()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L112) **return_statement** `return m_pClient[dwClient].GetCryptKey();`


### CClientManager::SetCryptKey — [L115–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L115-L120)

`void CClientManager::SetCryptKey(DWORD dwClient, CRYPT_KEY ck)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L119) **call_expression** `m_pClient[dwClient].SetCryptKey(ck)`


### CClientManager::ResetUserID — [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L122-L125)

`void CClientManager::ResetUserID(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L124) **call_expression** `m_pClient[dwClient].ResetUserID()`


### CClientManager::IsOnline — [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L127-L131)

`bool CClientManager::IsOnline(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L130) **call_expression** `m_pClient[dwClient].IsOnline()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L130) **return_statement** `return m_pClient[dwClient].IsOnline();`


### CClientManager::IsOffline — [L133–137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L133-L137)

`bool CClientManager::IsOffline(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L136) **call_expression** `m_pClient[dwClient].IsOffline()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L136) **return_statement** `return m_pClient[dwClient].IsOffline();`


### CClientManager::GetFreeClientID — [L141–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L141-L162)

`int CClientManager::GetFreeClientID(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L143) **call_expression** `LockOn()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L144) **call_expression** `m_deqSleepCID.empty()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L144) **if_statement** `if (m_deqSleepCID.empty())`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L146) **call_expression** `LockOff()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L148) **call_expression** `ResetPreSleepCID()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L149) **return_statement** `return NET_ERROR;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L153) **call_expression** `m_deqSleepCID.front()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L153) **init_declarator** `nClient = m_deqSleepCID.front()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L154) **call_expression** `m_deqSleepCID.pop_front()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L156) **call_expression** `m_mapSleepCID.erase( m_mapSleepCID.find(nClient) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L156) **call_expression** `m_mapSleepCID.find(nClient)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L157) **call_expression** `m_pClient[nClient].SetOnLine()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L159) **call_expression** `LockOff()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L160) **return_statement** `return nClient;`


### CClientManager::ConnectIPCheck — [L166–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L166-L202)

`void CClientManager::ConnectIPCheck(char *pszIP)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L168) **call_expression** `LockOn()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L169) **init_declarator** `iSameIPCount = 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L170) **assignment_expression** `i = 0`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L170) **binary_expression** `i < m_vecConnectIP.size()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L170) **call_expression** `m_vecConnectIP.size()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L170) **for_statement** `for( i = 0; i < m_vecConnectIP.size(); i++ )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L170) **update_expression** `i++`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L172) **binary_expression** `pszIP == m_vecConnectIP[i]`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L172) **if_statement** `if( pszIP == m_vecConnectIP[i] )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L174) **update_expression** `iSameIPCount++`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L178) **binary_expression** `iSameIPCount >= 10`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L178) **if_statement** `if( iSameIPCount >= 10 )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L180) **call_expression** `CConsoleMessage::GetInstance()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L180) **call_expression** `CConsoleMessage::GetInstance()->Write( _T( "<string>"), pszIP )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L180) **call_expression** `_T( "<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L182) **assignment_expression** `i = 0`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L182) **binary_expression** `i < m_vecConnectIP.size()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L182) **call_expression** `m_vecConnectIP.size()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L182) **for_statement** `for( i = 0; i < m_vecConnectIP.size(); i++ )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L182) **update_expression** `i++`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L184) **binary_expression** `pszIP == m_vecConnectIP[i]`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L184) **if_statement** `if( pszIP == m_vecConnectIP[i] )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L186) **binary_expression** `m_vecConnectIP.begin() + i`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L186) **call_expression** `m_vecConnectIP.begin()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L186) **call_expression** `m_vecConnectIP.erase( m_vecConnectIP.begin() + i )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L187) **update_expression** `i--`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L191) **call_expression** `m_vecConnectIP.push_back(pszIP)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L192) **binary_expression** `m_vecConnectIP.size() > 30`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L192) **call_expression** `m_vecConnectIP.size()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L192) **if_statement** `if( m_vecConnectIP.size() > 30 )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L193) **call_expression** `m_vecConnectIP.begin()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L193) **call_expression** `m_vecConnectIP.erase( m_vecConnectIP.begin() )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L197) **call_expression** `LockOff()`


### CClientManager::ResetPreSleepCID — [L206–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L206-L230)

`void CClientManager::ResetPreSleepCID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L208) **call_expression** `LockOn()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L209) **init_declarator** `nTemp = -1`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L210) **call_expression** `m_vecSleepCID.size()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L210) **init_declarator** `vecSize = m_vecSleepCID.size()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L211) **binary_expression** `i < vecSize`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L211) **for_statement** `for ( size_t i = 0; i < vecSize; ++i )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L211) **init_declarator** `i = 0`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L211) **update_expression** `++i`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L213) **binary_expression** `nTemp != m_vecSleepCID[i]`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L213) **if_statement** `if (nTemp != m_vecSleepCID[i] )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L215) **binary_expression** `m_mapSleepCID.count(m_vecSleepCID[i]) == 0`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L215) **call_expression** `m_mapSleepCID.count(m_vecSleepCID[i])`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L215) **if_statement** `if( m_mapSleepCID.count(m_vecSleepCID[i]) == 0 )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L217) **call_expression** `m_deqSleepCID.push_back(m_vecSleepCID[i])`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L218) **call_expression** `m_mapSleepCID.insert( std::make_pair( m_vecSleepCID[i], TRUE ) )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L218) **call_expression** `std::make_pair( m_vecSleepCID[i], TRUE )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L220) **assignment_expression** `nTemp = m_vecSleepCID[i]`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L222) **call_expression** `CConsoleMessage::GetInstance()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L222) **call_expression** `CConsoleMessage::GetInstance()->Write( _T( "<string>"), m_vecSleepCID[i] )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L222) **call_expression** `_T( "<string>")`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L225) **call_expression** `CConsoleMessage::GetInstance()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L225) **call_expression** `CConsoleMessage::GetInstance()->Write( _T( "<string>" ), m_vecSleepCID[i] )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L225) **call_expression** `_T( "<string>" )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L228) **call_expression** `m_vecSleepCID.clear()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L229) **call_expression** `LockOff()`


### CClientManager::GetMaxClient — [L232–235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L232-L235)

`int CClientManager::GetMaxClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L234) **return_statement** `return m_nMaxClient;`


### CClientManager::SetAcceptedClient — [L239–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L239-L268)

`int CClientManager::SetAcceptedClient(DWORD dwClient, SOCKET sSocket)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L241) **init_declarator** `nRetCode = 0`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L243) **binary_expression** `m_pClient+dwClient`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L243) **cast_expression** `(CNetUser*) (m_pClient+dwClient)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L243) **init_declarator** `* pData = (CNetUser*) (m_pClient+dwClient)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L245) **binary_expression** `pData == NULL`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L245) **if_statement** `if (pData == NULL)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L245) **return_statement** `return NET_ERROR;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L247) **binary_expression** `pData->SetAcceptedClient(sSocket) == NET_OK`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L247) **call_expression** `pData->SetAcceptedClient(sSocket)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L247) **if_statement** `if (pData->SetAcceptedClient(sSocket) == NET_OK)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L250) **call_expression** `IPAddClient( pData->GetIP(), dwClient )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L250) **call_expression** `pData->GetIP()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L252) **call_expression** `CConsoleMessage::GetInstance()`
- [L252–256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L252-L256) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"), dwClient, pData->GetIP(), pData->GetPort() )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L253) **call_expression** `_T("<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L255) **call_expression** `pData->GetIP()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L256) **call_expression** `pData->GetPort()`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L257) **return_statement** `return NET_OK;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L261) **call_expression** `CConsoleMessage::GetInstance()`
- [L261–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L261-L265) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClient, pData->GetIP(), pData->GetPort() )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L262) **call_expression** `_T("<string>")`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L264) **call_expression** `pData->GetIP()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L265) **call_expression** `pData->GetPort()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L266) **return_statement** `return NET_ERROR;`


### CClientManager::CloseAllClient — [L270–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L270-L280)

`void CClientManager::CloseAllClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L272) **init_declarator** `nMaxClient = 0`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L273) **init_declarator** `i = 0`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L274) **assignment_expression** `nMaxClient = m_nMaxClient`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L276) **assignment_expression** `i=0`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L276) **binary_expression** `i<nMaxClient`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L276) **for_statement** `for (i=0; i<nMaxClient; i++)`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L276) **update_expression** `i++`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L278) **call_expression** `CloseClient(i)`


### CClientManager::CloseClient — [L307–329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L307-L329)

`int CClientManager::CloseClient(DWORD dwClient, bool bOnlineCheck)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L309) **init_declarator** `nResult = 0`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L311) **call_expression** `LockOn()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L312) **binary_expression** `bOnlineCheck == FALSE`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L312) **binary_expression** `m_pClient[dwClient].IsOnline() \|\| bOnlineCheck == FALSE`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L312) **call_expression** `m_pClient[dwClient].IsOnline()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L312) **if_statement** `if ( m_pClient[dwClient].IsOnline() \|\| bOnlineCheck == FALSE )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L315) **call_expression** `IPRemoveClient( m_pClient[dwClient].GetIP(), dwClient )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L315) **call_expression** `m_pClient[dwClient].GetIP()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L318) **assignment_expression** `nResult = m_pClient[dwClient].CloseClient()`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L318) **call_expression** `m_pClient[dwClient].CloseClient()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L321) **binary_expression** `dwClient >= NET_RESERVED_SLOT`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L321) **if_statement** `if ( dwClient >= NET_RESERVED_SLOT )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L323) **call_expression** `m_vecSleepCID.push_back( dwClient )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L326) **call_expression** `LockOff()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L328) **return_statement** `return nResult;`


### CClientManager::ReleaseClientID — [L331–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L331-L346)

`int CClientManager::ReleaseClientID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L333) **call_expression** `LockOn()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L334) **binary_expression** `dwClient >= NET_RESERVED_SLOT`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L334) **if_statement** `if (dwClient >= NET_RESERVED_SLOT)`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L336) **call_expression** `m_vecSleepCID.push_back(dwClient)`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L338) **call_expression** `LockOff()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L339) **return_statement** `return NET_OK;`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L343) **call_expression** `LockOff()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L344) **return_statement** `return NET_ERROR;`


### CClientManager::Reset — [L348–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L348-L353)

`void CClientManager::Reset(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L350) **call_expression** `LockOn()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L351) **call_expression** `m_pClient[dwClient].Reset()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L352) **call_expression** `LockOff()`


### CClientManager::GetCurrentClientNumber — [L356–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L356-L359)

`int CClientManager::GetCurrentClientNumber(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L358) **binary_expression** `m_nMaxClient - (int) m_deqSleepCID.size()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L358) **call_expression** `m_deqSleepCID.size()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L358) **cast_expression** `(int) m_deqSleepCID.size()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L358) **return_statement** `return m_nMaxClient - (int) m_deqSleepCID.size();`


### CClientManager::GetNetMode — [L361–364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L361-L364)

`int CClientManager::GetNetMode(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L363) **call_expression** `m_pClient[dwClient].GetNetMode()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L363) **return_statement** `return m_pClient[dwClient].GetNetMode();`


### CClientManager::SetNetMode — [L366–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L366-L369)

`void CClientManager::SetNetMode(DWORD dwClient, int nMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L368) **call_expression** `m_pClient[dwClient].SetNetMode(nMode)`


### CClientManager::GetClientIP — [L371–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L371-L374)

`char* CClientManager::GetClientIP(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L373) **call_expression** `m_pClient[dwClient].GetIP()`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L373) **return_statement** `return m_pClient[dwClient].GetIP();`


### CClientManager::GetClientPort — [L376–379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L376-L379)

`USHORT CClientManager::GetClientPort(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L378) **call_expression** `m_pClient[dwClient].GetPort()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L378) **return_statement** `return m_pClient[dwClient].GetPort();`


### CClientManager::addRcvMsg — [L381–390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L381-L390)

`int CClientManager::addRcvMsg(DWORD dwClient, void* pMsg, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L385) **call_expression** `ASSERT(pMsg)`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L387) **update_expression** `m_dwInPacketCount++`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L388) **assignment_expression** `m_dwInPacketSize += dwSize`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L389) **call_expression** `m_pClient[dwClient].addRcvMsg(pMsg, dwSize)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L389) **return_statement** `return m_pClient[dwClient].addRcvMsg(pMsg, dwSize);`


### CClientManager::getRcvMsg — [L392–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L392-L396)

`void* CClientManager::getRcvMsg(DWORD dwClient,bool bClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L395) **call_expression** `m_pClient[dwClient].getRcvMsg(bClient)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L395) **return_statement** `return m_pClient[dwClient].getRcvMsg(bClient);`


### CClientManager::ResetRcvBuffer — [L399–402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L399-L402)

`void CClientManager::ResetRcvBuffer(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L401) **call_expression** `m_pClient[dwClient].ResetRcvBuffer()`


### CClientManager::GetSocket — [L404–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L404-L407)

`SOCKET CClientManager::GetSocket(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L406) **call_expression** `m_pClient[dwClient].GetSOCKET()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L406) **return_statement** `return m_pClient[dwClient].GetSOCKET();`


### CClientManager::CloseSocket — [L409–412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L409-L412)

`void CClientManager::CloseSocket(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L411) **call_expression** `m_pClient[dwClient].CloseSocket()`


### CClientManager::SendClientFinal — [L414–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L414-L428)

`void CClientManager::SendClientFinal()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L416) **init_declarator** `dwSendSize = 0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L417) **binary_expression** `dwClient < (DWORD) m_nMaxClient`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L417) **cast_expression** `(DWORD) m_nMaxClient`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L417) **for_statement** `for (DWORD dwClient=0; dwClient < (DWORD) m_nMaxClient; ++dwClient)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L417) **init_declarator** `dwClient=0`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L417) **update_expression** `++dwClient`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L419) **assignment_expression** `dwSendSize = m_pClient[dwClient].getSendSize()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L419) **call_expression** `m_pClient[dwClient].getSendSize()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L420) **binary_expression** `dwSendSize > 0`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L420) **if_statement** `if (dwSendSize > 0)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L423) **update_expression** `m_dwOutCompressCount++`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L424) **assignment_expression** `m_dwOutCompressSize += dwSendSize`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L425) **call_expression** `SendClient2(dwClient, m_pClient[dwClient].getSendBuffer())`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L425) **call_expression** `m_pClient[dwClient].getSendBuffer()`


### CClientManager::SendClient — [L430–480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L430-L480)

`int CClientManager::SendClient(DWORD dwClient, LPVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L432) **binary_expression** `NULL == pBuffer`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L432) **if_statement** `if (NULL == pBuffer)`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L432) **return_statement** `return NET_ERROR;`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L434) **cast_expression** `(NET_MSG_GENERIC*) pBuffer`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L434) **init_declarator** `* pNmg = (NET_MSG_GENERIC*) pBuffer`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L436) **init_declarator** `dwSendSize = pNmg->dwSize`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L437) **update_expression** `m_dwOutPacketCount++`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L438) **assignment_expression** `m_dwOutPacketSize += dwSendSize`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L440) **call_expression** `m_pClient[dwClient].addSendMsg(pNmg, dwSendSize)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L440) **init_declarator** `nResult = m_pClient[dwClient].addSendMsg(pNmg, dwSendSize)`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L442) **switch_statement** `switch (nResult)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L444) **case_statement** `case CSendMsgBuffer::BUFFER_ERROR`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L445) **return_statement** `return NET_ERROR;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L446) **break_statement** `break;`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L448) **case_statement** `case CSendMsgBuffer::BUFFER_ADDED`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L449) **break_statement** `break;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L451) **case_statement** `case CSendMsgBuffer::BUFFER_SEND`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L452) **assignment_expression** `dwSendSize = m_pClient[dwClient].getSendSize()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L452) **call_expression** `m_pClient[dwClient].getSendSize()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L453) **binary_expression** `dwSendSize > 0`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L453) **if_statement** `if (dwSendSize > 0)`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L456) **update_expression** `m_dwOutCompressCount++`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L457) **assignment_expression** `m_dwOutCompressSize += dwSendSize`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L458) **call_expression** `SendClient2(dwClient, m_pClient[dwClient].getSendBuffer())`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L458) **call_expression** `m_pClient[dwClient].getSendBuffer()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L460) **break_statement** `break;`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L462) **case_statement** `case CSendMsgBuffer::BUFFER_SEND_ADD`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L463) **assignment_expression** `dwSendSize = m_pClient[dwClient].getSendSize()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L463) **call_expression** `m_pClient[dwClient].getSendSize()`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L464) **binary_expression** `dwSendSize > 0`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L464) **if_statement** `if (dwSendSize > 0)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L467) **update_expression** `m_dwOutCompressCount++`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L468) **assignment_expression** `m_dwOutCompressSize += dwSendSize`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L469) **call_expression** `SendClient2(dwClient, m_pClient[dwClient].getSendBuffer())`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L469) **call_expression** `m_pClient[dwClient].getSendBuffer()`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L470) **call_expression** `m_pClient[dwClient].addSendMsg(pBuffer, pNmg->dwSize)`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L472) **break_statement** `break;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L474) **case_statement** `default`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L475) **return_statement** `return NET_ERROR;`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L476) **break_statement** `break;`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L479) **return_statement** `return NET_OK;`


### CClientManager::SendClient2 — [L482–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L482-L520)

`int CClientManager::SendClient2(DWORD dwClient, LPVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L484) **binary_expression** `pBuffer == NULL`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L484) **if_statement** `if (pBuffer == NULL)`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L486) **call_expression** `CConsoleMessage::GetInstance()`
- [L486–487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L486-L487) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L487) **call_expression** `_T("<string>")`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L488) **return_statement** `return NET_ERROR;`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L491) **init_declarator** `pIoWrite = NULL`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L492) **init_declarator** `* pNmg = NULL`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L493) **init_declarator** `dwSndBytes = 0`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L495) **call_expression** `assert(pBuffer)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L496) **assignment_expression** `pNmg = (NET_MSG_GENERIC*) pBuffer`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L496) **cast_expression** `(NET_MSG_GENERIC*) pBuffer`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L497) **assignment_expression** `dwSndBytes = pNmg->dwSize`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L498) **binary_expression** `dwSndBytes > NET_DATA_BUFSIZE`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L498) **if_statement** `if (dwSndBytes > NET_DATA_BUFSIZE)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L500) **call_expression** `CConsoleMessage::GetInstance()`
- [L500–501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L500-L501) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L501) **call_expression** `_T("<string>")`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L502) **return_statement** `return NET_ERROR;`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L506) **assignment_expression** `pIoWrite = (LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_SEND_POSTED)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L506) **call_expression** `GetFreeOverIO(NET_SEND_POSTED)`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L506) **cast_expression** `(LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_SEND_POSTED)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L508) **binary_expression** `pIoWrite == NULL`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L508) **if_statement** `if (pIoWrite == NULL)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L510) **return_statement** `return NET_ERROR;`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L515) **call_expression** `CopyMemory( pIoWrite->Buffer, pNmg, dwSndBytes )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L516) **assignment_expression** `pIoWrite->dwTotalBytes = dwSndBytes`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L517) **call_expression** `SendClient2( dwClient, pIoWrite, dwSndBytes )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L517) **return_statement** `return SendClient2( dwClient, pIoWrite, dwSndBytes );`


### CClientManager::SendClient2 — [L522–578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L522-L578)

`int CClientManager::SendClient2( DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L530) **init_declarator** `nRetCode = 0`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L531) **init_declarator** `dwFlags = 0`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L532) **init_declarator** `dwSndSize = dwSize`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L534) **assignment_expression** `PerIoData->OperationType = NET_SEND_POSTED`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L535) **assignment_expression** `PerIoData->DataBuf.len = (u_long) dwSize`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L535) **cast_expression** `(u_long) dwSize`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L537) **call_expression** `GetSocket(dwClient)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L537) **init_declarator** `sSocket = GetSocket(dwClient)`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L538) **binary_expression** `sSocket == INVALID_SOCKET`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L538) **if_statement** `if (sSocket == INVALID_SOCKET)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L540) **call_expression** `ReleaseOperationData(PerIoData)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L541) **call_expression** `CloseClient(dwClient)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L542) **return_statement** `return NET_ERROR;`
- [L545–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L545-L551) **assignment_expression** `nRetCode = ::WSASend(sSocket, &(PerIoData->DataBuf), 1, &dwSndSize, dwFlags, &(PerIoData->Overlapped), NULL)`
- [L545–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L545-L551) **call_expression** `::WSASend(sSocket, &(PerIoData->DataBuf), 1, &dwSndSize, dwFlags, &(PerIoData->Overlapped), NULL)`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L552) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L552) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L554) **assignment_expression** `nRetCode = ::WSAGetLastError()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L554) **call_expression** `::WSAGetLastError()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L559) **binary_expression** `nRetCode != WSA_IO_PENDING`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L559) **if_statement** `if (nRetCode != WSA_IO_PENDING)`
- [L562–566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L562-L566) **call_expression** `::PostQueuedCompletionStatus( m_hIOServer, 0, dwClient, &(PerIoData->Overlapped) )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L568) **call_expression** `CConsoleMessage::GetInstance()`
- [L568–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L568-L571) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClient, nRetCode )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L569) **call_expression** `_T("<string>")`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L573) **return_statement** `return NET_ERROR;`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L577) **return_statement** `return NET_OK;`


### CClientManager::GetSlotAgentClient — [L581–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L581-L584)

`DWORD CClientManager::GetSlotAgentClient(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L583) **call_expression** `m_pClient[dwClient].GetSlotAgentClient()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L583) **return_statement** `return m_pClient[dwClient].GetSlotAgentClient();`


### CClientManager::GetSlotAgentField — [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L587-L590)

`DWORD CClientManager::GetSlotAgentField (DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L589) **call_expression** `m_pClient[dwClient].GetSlotAgentField()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L589) **return_statement** `return m_pClient[dwClient].GetSlotAgentField();`


### CClientManager::GetSlotFieldAgent — [L593–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L593-L596)

`DWORD CClientManager::GetSlotFieldAgent (DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L595) **call_expression** `m_pClient[dwClient].GetSlotFieldAgent()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L595) **return_statement** `return m_pClient[dwClient].GetSlotFieldAgent();`


### CClientManager::GetSlotFieldClient — [L599–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L599-L602)

`DWORD CClientManager::GetSlotFieldClient(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L601) **call_expression** `m_pClient[dwClient].GetSlotFieldClient()`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L601) **return_statement** `return m_pClient[dwClient].GetSlotFieldClient();`


### CClientManager::SetSlotAgentClient — [L605–608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L605-L608)

`void CClientManager::SetSlotAgentClient(DWORD dwClient, DWORD dwSlot)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L607) **call_expression** `m_pClient[dwClient].SetSlotAgentClient(dwSlot)`


### CClientManager::SetSlotAgentField — [L611–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L611-L614)

`void CClientManager::SetSlotAgentField (DWORD dwClient, DWORD dwSlot)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L613) **call_expression** `m_pClient[dwClient].SetSlotAgentField(dwSlot)`


### CClientManager::SetSlotFieldAgent — [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L617-L620)

`void CClientManager::SetSlotFieldAgent (DWORD dwClient, DWORD dwSlot)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L619) **call_expression** `m_pClient[dwClient].SetSlotFieldAgent(dwSlot)`


### CClientManager::SetSlotFieldClient — [L623–626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L623-L626)

`void CClientManager::SetSlotFieldClient(DWORD dwClient, DWORD dwSlot)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L625) **call_expression** `m_pClient[dwClient].SetSlotFieldClient(dwSlot)`


### CClientManager::SetSlotType — [L628–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L628-L631)

`void CClientManager::SetSlotType(DWORD dwClient, DWORD dwType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L630) **call_expression** `m_pClient[dwClient].SetSlotType(dwType)`


### CClientManager::IsClientSlot — [L633–636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L633-L636)

`bool CClientManager::IsClientSlot(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L635) **call_expression** `m_pClient[dwClient].IsClientSlot()`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L635) **return_statement** `return m_pClient[dwClient].IsClientSlot();`


### CClientManager::IsAgentSlot — [L638–641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L638-L641)

`bool CClientManager::IsAgentSlot(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L640) **call_expression** `m_pClient[dwClient].IsAgentSlot()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L640) **return_statement** `return m_pClient[dwClient].IsAgentSlot();`


### CClientManager::IsFieldSlot — [L643–646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L643-L646)

`bool CClientManager::IsFieldSlot(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L645) **call_expression** `m_pClient[dwClient].IsFieldSlot()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L645) **return_statement** `return m_pClient[dwClient].IsFieldSlot();`


### CClientManager::GetSlotType — [L648–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L648-L651)

`DWORD CClientManager::GetSlotType(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L650) **call_expression** `m_pClient[dwClient].GetSlotType()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L650) **return_statement** `return m_pClient[dwClient].GetSlotType();`


### CClientManager::ResetHeartBeat — [L653–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L653-L656)

`void CClientManager::ResetHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L655) **call_expression** `m_pClient[dwClient].ResetHeartBeat()`


### CClientManager::SetHeartBeat — [L658–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L658-L661)

`void CClientManager::SetHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L660) **call_expression** `m_pClient[dwClient].SetHeartBeat()`


### CClientManager::CheckHeartBeat — [L663–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L663-L666)

`bool CClientManager::CheckHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L665) **call_expression** `m_pClient[dwClient].CheckHeartBeat()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L665) **return_statement** `return m_pClient[dwClient].CheckHeartBeat();`


### CClientManager::GspSetUserID — [L668–671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L668-L671)

`void CClientManager::GspSetUserID( DWORD dwClient, const TCHAR* szGspUserID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L670) **call_expression** `m_pClient[dwClient].GspSetUserID( szGspUserID )`


### CClientManager::GspGetUserID — [L673–676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L673-L676)

`TCHAR* CClientManager::GspGetUserID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L675) **call_expression** `m_pClient[dwClient].GspGetUserID()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L675) **return_statement** `return m_pClient[dwClient].GspGetUserID();`


### CClientManager::SetUserID — [L678–681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L678-L681)

`void CClientManager::SetUserID( DWORD dwClient, const TCHAR* szUserID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L680) **call_expression** `m_pClient[dwClient].SetUserID( szUserID )`


### CClientManager::GetUserID — [L683–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L683-L686)

`TCHAR* CClientManager::GetUserID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L685) **call_expression** `m_pClient[dwClient].GetUserID()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L685) **return_statement** `return m_pClient[dwClient].GetUserID();`


### CClientManager::SetUserNum — [L688–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L688-L691)

`void CClientManager::SetUserNum(DWORD dwClient, INT nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L690) **call_expression** `m_pClient[dwClient].SetUserNum(nUserNum)`


### CClientManager::SetLoginTime — [L693–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L693-L696)

`void CClientManager::SetLoginTime(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L695) **call_expression** `m_pClient[dwClient].SetLoginTime()`


### CClientManager::SetGaeaID — [L698–701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L698-L701)

`void CClientManager::SetGaeaID(DWORD dwClient, DWORD dwGaeaID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L700) **call_expression** `m_pClient[dwClient].SetGaeaID(dwGaeaID)`


### CClientManager::GetLoginTime — [L731–737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L731-L737)

`INT CClientManager::GetLoginTime(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L734) **assignment_expression** `crtTime = CTime::GetCurrentTime()`
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L734) **call_expression** `CTime::GetCurrentTime()`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L735) **binary_expression** `crtTime - m_pClient[dwClient].GetLoginTime()`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L735) **call_expression** `m_pClient[dwClient].GetLoginTime()`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L735) **init_declarator** `ts = crtTime - m_pClient[dwClient].GetLoginTime()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L736) **call_expression** `ts.GetTotalMinutes()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L736) **cast_expression** `(INT) ts.GetTotalMinutes()`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L736) **return_statement** `return (INT) ts.GetTotalMinutes();`


### CClientManager::GetLoginTimeEx — [L739–742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L739-L742)

`CTime CClientManager::GetLoginTimeEx(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L741) **call_expression** `m_pClient[dwClient].GetLoginTime()`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L741) **return_statement** `return m_pClient[dwClient].GetLoginTime();`


### CClientManager::GetUserNum — [L744–751](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L744-L751)

`int CClientManager::GetUserNum(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L746) **binary_expression** `dwClient >= (DWORD)m_nMaxClient`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L746) **cast_expression** `(DWORD)m_nMaxClient`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L746) **if_statement** `if ( dwClient >= (DWORD)m_nMaxClient )`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L747) **return_statement** `return -1;`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L749) **call_expression** `m_pClient[dwClient].GetUserNum()`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L749) **return_statement** `return m_pClient[dwClient].GetUserNum();`


### CClientManager::GetGaeaID — [L753–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L753-L756)

`DWORD CClientManager::GetGaeaID(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L755) **call_expression** `m_pClient[dwClient].GetGaeaID()`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L755) **return_statement** `return m_pClient[dwClient].GetGaeaID();`


### CClientManager::IsGaming — [L762–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L762-L774)

`bool CClientManager::IsGaming(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **binary_expression** `m_pClient[dwClient].GetGaeaID() != GAEAID_NULL`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **binary_expression** `m_pClient[dwClient].GetSlotType() == NET_SLOT_CLIENT`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **binary_expression** `m_pClient[dwClient].IsOnline() && m_pClient[dwClient].GetGaeaID() != GAEAID_NULL`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **binary_expression** `m_pClient[dwClient].IsOnline() && m_pClient[dwClient].GetGaeaID() != GAEAID_NULL && m_pClient[dwClient].GetSlotType() == NET_SLOT_CLIENT`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **call_expression** `m_pClient[dwClient].GetGaeaID()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **call_expression** `m_pClient[dwClient].GetSlotType()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **call_expression** `m_pClient[dwClient].IsOnline()`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L766) **if_statement** `if (m_pClient[dwClient].IsOnline() && m_pClient[dwClient].GetGaeaID() != GAEAID_NULL && m_pClient[dwClient].GetSlotType() == NET_SLOT_CLIENT)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L767) **return_statement** `return true;`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L773) **return_statement** `return false;`


### CClientManager::SetChaNum — [L776–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L776-L779)

`void CClientManager::SetChaNum(DWORD dwClient, int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L778) **call_expression** `m_pClient[dwClient].SetChaNum(nChaNum)`


### CClientManager::GetChaNum — [L781–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L781-L784)

`int CClientManager::GetChaNum(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L783) **call_expression** `m_pClient[dwClient].GetChaNum()`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L783) **return_statement** `return m_pClient[dwClient].GetChaNum();`


### CClientManager::SetUserType — [L786–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L786-L789)

`void CClientManager::SetUserType(DWORD dwClient, int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L788) **call_expression** `m_pClient[dwClient].SetUserType(nType)`


### CClientManager::GetUserType — [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L791-L794)

`int CClientManager::GetUserType(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L793) **call_expression** `m_pClient[dwClient].GetUserType()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L793) **return_statement** `return m_pClient[dwClient].GetUserType();`


### CClientManager::SetChaRemain — [L796–799](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L796-L799)

`void CClientManager::SetChaRemain(DWORD dwClient, WORD wChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L798](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L798) **call_expression** `m_pClient[dwClient].SetChaRemain(wChaNum)`


### CClientManager::SetChaTestRemain — [L801–804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L801-L804)

`void CClientManager::SetChaTestRemain(DWORD dwClient, WORD wChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L803](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L803) **call_expression** `m_pClient[dwClient].SetChaTestRemain(wChaNum)`


### CClientManager::GetChaRemain — [L806–809](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L806-L809)

`WORD CClientManager::GetChaRemain(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L808) **call_expression** `m_pClient[dwClient].GetChaRemain()`
- [L808](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L808) **return_statement** `return m_pClient[dwClient].GetChaRemain();`


### CClientManager::GetChaTestRemain — [L811–814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L811-L814)

`WORD CClientManager::GetChaTestRemain(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L813) **call_expression** `m_pClient[dwClient].GetChaTestRemain()`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L813) **return_statement** `return m_pClient[dwClient].GetChaTestRemain();`


### CClientManager::GetPremiumDate — [L816–819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L816-L819)

`__time64_t CClientManager::GetPremiumDate(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L818) **call_expression** `m_pClient[dwClient].GetPremiumDate()`
- [L818](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L818) **return_statement** `return m_pClient[dwClient].GetPremiumDate();`


### CClientManager::SetPremiumDate — [L821–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L821-L824)

`void CClientManager::SetPremiumDate(DWORD dwClient, __time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L823](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L823) **call_expression** `m_pClient[dwClient].SetPremiumDate(tTime)`


### CClientManager::GetChatBlockDate — [L826–829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L826-L829)

`__time64_t CClientManager::GetChatBlockDate(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L828) **call_expression** `m_pClient[dwClient].GetChatBlockDate()`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L828) **return_statement** `return m_pClient[dwClient].GetChatBlockDate();`


### CClientManager::SetChatBlockDate — [L831–834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L831-L834)

`void CClientManager::SetChatBlockDate(DWORD dwClient, __time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L833) **call_expression** `m_pClient[dwClient].SetChatBlockDate(tTime)`


### CClientManager::SetChannel — [L836–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L836-L839)

`void CClientManager::SetChannel(DWORD dwClient, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L838) **call_expression** `m_pClient[dwClient].SetChannel(nChannel)`


### CClientManager::GetChannel — [L841–844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L841-L844)

`int CClientManager::GetChannel(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L843) **call_expression** `m_pClient[dwClient].GetChannel()`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L843) **return_statement** `return m_pClient[dwClient].GetChannel();`


### CClientManager::nProtectSetAuthQuery — [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L847-L850)

`bool CClientManager::nProtectSetAuthQuery(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L849) **call_expression** `m_pClient[dwClient].nProtectSetAuthQuery()`
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L849) **return_statement** `return m_pClient[dwClient].nProtectSetAuthQuery();`


### CClientManager::nProtectGetAuthQuery — [L853–856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L853-L856)

`GG_AUTH_DATA CClientManager::nProtectGetAuthQuery(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L855) **call_expression** `m_pClient[dwClient].nProtectGetAuthQuery()`
- [L855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L855) **return_statement** `return m_pClient[dwClient].nProtectGetAuthQuery();`


### CClientManager::nProtectGetAuthAnswer — [L859–862](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L859-L862)

`GG_AUTH_DATA CClientManager::nProtectGetAuthAnswer( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L861) **call_expression** `m_pClient[dwClient].nProtectGetAuthAnswer()`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L861) **return_statement** `return m_pClient[dwClient].nProtectGetAuthAnswer();`


### CClientManager::nProtectSetAuthAnswer — [L865–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L865-L868)

`void CClientManager::nProtectSetAuthAnswer(DWORD dwClient, GG_AUTH_DATA& ggad)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L867) **call_expression** `m_pClient[dwClient].nProtectSetAuthAnswer(ggad)`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L867) **return_statement** `return m_pClient[dwClient].nProtectSetAuthAnswer(ggad);`


### CClientManager::nProtectCheckAuthAnswer — [L871–874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L871-L874)

`DWORD CClientManager::nProtectCheckAuthAnswer(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L873) **call_expression** `m_pClient[dwClient].nProtectCheckAuthAnswer()`
- [L873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L873) **return_statement** `return m_pClient[dwClient].nProtectCheckAuthAnswer();`


### CClientManager::nProtectResetAuth — [L877–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L877-L880)

`void CClientManager::nProtectResetAuth(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L879) **call_expression** `m_pClient[dwClient].nProtectResetAuth()`


### CClientManager::SetRandomPassNumber — [L882–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L882-L885)

`void CClientManager::SetRandomPassNumber(DWORD dwClient, int nNumber)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L884) **call_expression** `m_pClient[dwClient].SetRandomPassNumber(nNumber)`


### CClientManager::GetRandomPassNumber — [L887–890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L887-L890)

`int CClientManager::GetRandomPassNumber(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L889) **call_expression** `m_pClient[dwClient].GetRandomPassNumber()`
- [L889](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L889) **return_statement** `return m_pClient[dwClient].GetRandomPassNumber();`


### CClientManager::GetFreeOverIO — [L892–902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L892-L902)

`LPPER_IO_OPERATION_DATA CClientManager::GetFreeOverIO(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L894) **binary_expression** `NET_SEND_POSTED == nType`
- [L894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L894) **if_statement** `if (NET_SEND_POSTED == nType)`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L896) **call_expression** `m_pSendIOCP->GetFreeOverIO(nType)`
- [L896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L896) **return_statement** `return m_pSendIOCP->GetFreeOverIO(nType);`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L900) **call_expression** `m_pRecvIOCP->GetFreeOverIO(nType)`
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L900) **return_statement** `return m_pRecvIOCP->GetFreeOverIO(nType);`


### CClientManager::ReleaseOperationData — [L904–916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L904-L916)

`void CClientManager::ReleaseOperationData(PER_IO_OPERATION_DATA* pData)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L906) **binary_expression** `pData == NULL`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L906) **if_statement** `if (pData == NULL)`
- [L906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L906) **return_statement** `return;`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L908) **binary_expression** `NET_SEND_POSTED == pData->OperationType`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L908) **if_statement** `if (NET_SEND_POSTED == pData->OperationType)`
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L910) **call_expression** `m_pSendIOCP->Release(pData)`
- [L914](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L914) **call_expression** `m_pRecvIOCP->Release(pData)`


### CClientManager::resetPacketCount — [L919–927](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L919-L927)

`void CClientManager::resetPacketCount()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L921) **assignment_expression** `m_dwInPacketCount = 0`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L922) **assignment_expression** `m_dwInPacketSize = 0`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L923) **assignment_expression** `m_dwOutPacketCount = 0`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L924) **assignment_expression** `m_dwOutPacketSize = 0`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L925) **assignment_expression** `m_dwOutCompressCount = 0`
- [L926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L926) **assignment_expression** `m_dwOutCompressSize = 0`


### CClientManager::SetExtremeCreateM — [L930–933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L930-L933)

`void CClientManager::SetExtremeCreateM( DWORD dwClient, int nExtremeM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L932) **call_expression** `m_pClient[dwClient].SetExtremeCreateM( nExtremeM )`


### CClientManager::SetExtremeCreateW — [L936–939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L936-L939)

`void CClientManager::SetExtremeCreateW( DWORD dwClient, int nExtremeW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L938) **call_expression** `m_pClient[dwClient].SetExtremeCreateW( nExtremeW )`


### CClientManager::GetExtremeM — [L942–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L942-L945)

`int CClientManager::GetExtremeM( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L944) **call_expression** `m_pClient[dwClient].GetExtremeM()`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L944) **return_statement** `return m_pClient[dwClient].GetExtremeM();`


### CClientManager::GetExtremeW — [L948–951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L948-L951)

`int CClientManager::GetExtremeW( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L950) **call_expression** `m_pClient[dwClient].GetExtremeW()`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L950) **return_statement** `return m_pClient[dwClient].GetExtremeW();`


### CClientManager::SetExtremeCheckM — [L954–957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L954-L957)

`void CClientManager::SetExtremeCheckM( DWORD dwClient, int nExtremeCheckM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L956) **call_expression** `m_pClient[dwClient].SetExtremeCheckM( nExtremeCheckM )`


### CClientManager::SetExtremeCheckW — [L960–963](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L960-L963)

`void CClientManager::SetExtremeCheckW( DWORD dwClient, int nExtremeCheckW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L962) **call_expression** `m_pClient[dwClient].SetExtremeCheckW( nExtremeCheckW )`


### CClientManager::GetExtremeCheckM — [L966–969](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L966-L969)

`int CClientManager::GetExtremeCheckM( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L968) **call_expression** `m_pClient[dwClient].GetExtremeCheckM()`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L968) **return_statement** `return m_pClient[dwClient].GetExtremeCheckM();`


### CClientManager::GetExtremeCheckW — [L972–975](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L972-L975)

`int CClientManager::GetExtremeCheckW( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L974) **call_expression** `m_pClient[dwClient].GetExtremeCheckW()`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L974) **return_statement** `return m_pClient[dwClient].GetExtremeCheckW();`


### CClientManager::SetExtremeCreateDBM — [L980–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L980-L983)

`void CClientManager::SetExtremeCreateDBM( DWORD dwClient, int nExtremeDBM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L982) **call_expression** `m_pClient[dwClient].SetExtremeCreateDBM( nExtremeDBM )`


### CClientManager::SetExtremeCreateDBW — [L986–990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L986-L990)

`void CClientManager::SetExtremeCreateDBW( DWORD dwClient, int nExtremeDBW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L988) **call_expression** `m_pClient[dwClient].SetExtremeCreateDBW( nExtremeDBW )`


### CClientManager::GetExtremeDBM — [L993–996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L993-L996)

`int CClientManager::GetExtremeDBM(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L995) **call_expression** `m_pClient[dwClient].GetExtremeDBM()`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L995) **return_statement** `return m_pClient[dwClient].GetExtremeDBM();`


### CClientManager::GetExtremeDBW — [L999–1002](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L999-L1002)

`int CClientManager::GetExtremeDBW(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1001) **call_expression** `m_pClient[dwClient].GetExtremeDBW()`
- [L1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1001) **return_statement** `return m_pClient[dwClient].GetExtremeDBW();`


### CClientManager::SetThaiClass — [L1029–1032](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1029-L1032)

`void CClientManager::SetThaiClass( DWORD dwClient, int nThaiCC_Class )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1031) **call_expression** `m_pClient[dwClient].SetThaiClass( nThaiCC_Class )`


### CClientManager::GetThaiClass — [L1035–1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1035-L1038)

`int CClientManager::GetThaiClass( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1037) **call_expression** `m_pClient[dwClient].GetThaiClass()`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1037) **return_statement** `return m_pClient[dwClient].GetThaiClass();`


### CClientManager::SetMyClass — [L1042–1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1042-L1045)

`void CClientManager::SetMyClass( DWORD dwClient, int nMyCC_Class )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1044](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1044) **call_expression** `m_pClient[dwClient].SetMyClass( nMyCC_Class )`


### CClientManager::GetMyClass — [L1048–1051](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1048-L1051)

`int CClientManager::GetMyClass( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1050) **call_expression** `m_pClient[dwClient].GetMyClass()`
- [L1050](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1050) **return_statement** `return m_pClient[dwClient].GetMyClass();`


### CClientManager::SetChinaGameTime — [L1054–1057](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1054-L1057)

`void CClientManager::SetChinaGameTime( DWORD dwClient, int nChinaGameTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1056](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1056) **call_expression** `m_pClient[dwClient].SetChinaGameTime( nChinaGameTime )`


### CClientManager::GetChinaGameTime — [L1060–1063](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1060-L1063)

`int CClientManager::GetChinaGameTime( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1062) **call_expression** `m_pClient[dwClient].GetChinaGameTime()`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1062) **return_statement** `return m_pClient[dwClient].GetChinaGameTime();`


### CClientManager::SetChinaOfflineTime — [L1066–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1066-L1069)

`void CClientManager::SetChinaOfflineTime( DWORD dwClient, int nChinaOfflineTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1068) **call_expression** `m_pClient[dwClient].SetChinaOfflineTime( nChinaOfflineTime )`


### CClientManager::GetChinaOfflineTime — [L1072–1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1072-L1075)

`int CClientManager::GetChinaOfflineTime( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1074) **call_expression** `m_pClient[dwClient].GetChinaOfflineTime()`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1074) **return_statement** `return m_pClient[dwClient].GetChinaOfflineTime();`


### CClientManager::SetLastLoginDate — [L1078–1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1078-L1081)

`void CClientManager::SetLastLoginDate( DWORD dwClient, __time64_t tTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1080) **call_expression** `m_pClient[dwClient].SetLastLoginDate( tTime )`


### CClientManager::GetLastLoginDate — [L1083–1086](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1083-L1086)

`__time64_t CClientManager::GetLastLoginDate( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1085) **call_expression** `m_pClient[dwClient].GetLastLoginDate()`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1085) **return_statement** `return m_pClient[dwClient].GetLastLoginDate();`


### CClientManager::SetChinaUserAge — [L1089–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1089-L1092)

`void CClientManager::SetChinaUserAge( DWORD dwClient, int nChinaUserAge )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1091) **call_expression** `m_pClient[dwClient].SetChinaUserAge( nChinaUserAge )`


### CClientManager::GetChinaUserAge — [L1095–1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1095-L1098)

`int CClientManager::GetChinaUserAge( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1097) **call_expression** `m_pClient[dwClient].GetChinaUserAge()`
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1097) **return_statement** `return m_pClient[dwClient].GetChinaUserAge();`


### CClientManager::SetVTGameTime — [L1100–1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1100-L1103)

`void CClientManager::SetVTGameTime( DWORD dwClient, int nVTGameTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1102) **call_expression** `m_pClient[dwClient].SetVTGameTime( nVTGameTime )`


### CClientManager::GetVTGameTime — [L1106–1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1106-L1109)

`int CClientManager::GetVTGameTime( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1108) **call_expression** `m_pClient[dwClient].GetVTGameTime()`
- [L1108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1108) **return_statement** `return m_pClient[dwClient].GetVTGameTime();`


### CClientManager::IPSetClientMax — [L1203–1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1203-L1212)

`void CClientManager::IPSetClientMax( WORD _wMAX )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1205) **assignment_expression** `m_wClientIPMax = _wMAX`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1206) **binary_expression** `m_wClientIPMax == 0`
- [L1206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1206) **if_statement** `if ( m_wClientIPMax == 0 )`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1207) **call_expression** `CConsoleMessage::GetInstance()`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1207) **call_expression** `CConsoleMessage::GetInstance()->Write( _T( "<string>"), m_wClientIPMax )`
- [L1207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1207) **call_expression** `_T( "<string>")`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1210) **call_expression** `CConsoleMessage::GetInstance()`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1210) **call_expression** `CConsoleMessage::GetInstance()->Write( _T( "<string>"), m_wClientIPMax )`
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1210) **call_expression** `_T( "<string>")`


### CClientManager::IPAllowConnect — [L1214–1229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1214-L1229)

`BOOL CClientManager::IPAllowConnect( SOCKET _s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1216) **binary_expression** `m_wClientIPMax == 0`
- [L1216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1216) **if_statement** `if ( m_wClientIPMax == 0 )`
- [L1217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1217) **return_statement** `return TRUE;`
- [L1219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientManager.cpp#L1219) **call_expression** `m_mapClientIP.empty()`
