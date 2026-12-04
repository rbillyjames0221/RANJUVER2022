# RanSource/Lib_Network/s_CClientAgent.cpp — part 1

[Back to file index](s_CClientAgent.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L16) `s_CClientAgent.h` — relative-exact: [RanSource/Lib_Network/s_CClientAgent.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L17) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L18) `s_CCsvFile.h` — relative-exact: [RanSource/Lib_Network/s_CCsvFile.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CCsvFile.h)


## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L376) **declaration** `static int nSendFieldError = 0;`


## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L23) `#endif`


## Function list
- [L25–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L25-L38) `CClientAgent::CClientAgent( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer)` → [`CClientAgent`](../../symbols/92.md#sym-925a6d6c439376b270f286fcf32990c8e1567543)
- [L40–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L40-L49) `CClientAgent::~CClientAgent()` → [`~CClientAgent`](../../symbols/2d.md#sym-2d0c3c7c1c6bb27a8fca2cd7acb0e7df08ee7b84)
- [L51–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L51-L62) `int CClientAgent::SetAcceptedClient(DWORD dwClient, SOCKET sSocket)` → [`SetAcceptedClient`](../../symbols/53.md#sym-53adb24a9f4fd89db5ecb64c542657aa8a6847b3)
- [L66–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L66-L125) `int CClientAgent::ConnectFieldServer( DWORD dwClient, int nFieldServer, DWORD dwGaeaID, int nServerChannel )` → [`ConnectFieldServer`](../../symbols/b7.md#sym-b7c1dd50ce084936785ae3727941730e5cbf39ea)
- [L127–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L127-L246) `int CClientAgent::ConnectFieldServer(DWORD dwClient, unsigned long lServerIP, int nPort, DWORD dwGaeaID, int nServerChannel)` → [`ConnectFieldServer`](../../symbols/b7.md#sym-b7c1dd50ce084936785ae3727941730e5cbf39ea)
- [L250–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L250-L281) `int CClientAgent::CloseField( DWORD dwClient )` → [`CloseField`](../../symbols/53.md#sym-5367d43f1e222dfcc7a551b620b1ce103807e8f4)
- [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L283-L286) `SOCKET CClientAgent::GetFieldSocket(DWORD dwClient)` → [`GetFieldSocket`](../../symbols/6d.md#sym-6df3669c262f1c4c7ee1aa7d27523dc9c9a3e369)
- [L288–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L288-L305) `void CClientAgent::SendClientFinal()` → [`SendClientFinal`](../../symbols/82.md#sym-82131b7808ad06fb61cab30ffe551598f43250ba)
- [L307–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L307-L318) `int CClientAgent::Send(DWORD dwClient, LPVOID pBuffer)` → [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66)
- [L320–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L320-L331) `int CClientAgent::Send(DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize)` → [`Send`](../../symbols/9b.md#sym-9bc2575c3930437e80555f78757b783c842e8e66)
- [L333–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L333-L374) `int CClientAgent::SendField(DWORD dwClient, LPVOID pBuffer)` → [`SendField`](../../symbols/e0.md#sym-e0c32b9dbf9d322ba81ce3dc129ea00fef049feb)
- [L378–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L378-L453) `int CClientAgent::SendField( DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize )` → [`SendField`](../../symbols/e0.md#sym-e0c32b9dbf9d322ba81ce3dc129ea00fef049feb)
- [L455–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L455-L468) `int CClientAgent::addRcvMsg(DWORD dwClient, void* pMsg, DWORD dwSize)` → [`addRcvMsg`](../../symbols/71.md#sym-71b75baeb165d41475713cab379f69ad763ca9f8)
- [L470–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L470-L474) `void CClientAgent::ResetRcvBuffer(DWORD dwClient)` → [`ResetRcvBuffer`](../../symbols/0a.md#sym-0a2213b2080a9b34203735b7548db1a142599584)
- [L476–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L476-L482) `void* CClientAgent::getRcvMsg(DWORD dwClient)` → [`getRcvMsg`](../../symbols/93.md#sym-930d8bcfd0e91d0ffbd86cbb4a2ee236b348b26d)
- [L494–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L494-L498) `SOCKET CClientAgent::GetSocket(DWORD dwClient)` → [`GetSocket`](../../symbols/6f.md#sym-6f7bcf0e4686065d2be5e681908c4396cc310789)
- [L500–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L500-L503) `int CClientAgent::GetCurrentClientNumber(void)` → [`GetCurrentClientNumber`](../../symbols/85.md#sym-856c8f04f3d78d23002e9d8a36f7443522bbb0f0)
- [L505–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L505-L509) `void CClientAgent::SetHeartBeat(DWORD dwClient)` → [`SetHeartBeat`](../../symbols/58.md#sym-588a051f28f16cef69ad5602fdb2d3befbff09e3)
- [L511–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L511-L515) `void CClientAgent::ResetHeartBeat(DWORD dwClient)` → [`ResetHeartBeat`](../../symbols/48.md#sym-48cc32f7ef88de9c0aa9a38a66a5cd2d1ce5f192)
- [L517–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L517-L521) `bool CClientAgent::CheckHeartBeat(DWORD dwClient)` → [`CheckHeartBeat`](../../symbols/fb.md#sym-fbe46b1a4d956416793cf33eeb9962490c27836e)
- [L555–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L555-L559) `bool CClientAgent::IsOnline(DWORD dwClient)` → [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485)
- [L561–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L561-L565) `bool CClientAgent::IsFieldOnline(DWORD dwClient)` → [`IsFieldOnline`](../../symbols/64.md#sym-640059de921fe01adeadf322adc6b2afd9e0c3c0)
- [L567–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L567-L571) `DWORD CClientAgent::GetGaeaID(DWORD dwClient)` → [`GetGaeaID`](../../symbols/db.md#sym-dbd60313d02a743bf7156599e5688ad42a4ecdf4)
- [L573–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L573-L577) `int CClientAgent::GetChaNum(DWORD dwClient)` → [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610)
- [L579–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L579-L583) `DWORD CClientAgent::GetSlotType(DWORD dwClient)` → [`GetSlotType`](../../symbols/23.md#sym-23e63c821467a6ddd54b643f35e12854282ab9d3)
- [L585–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L585-L589) `TCHAR* CClientAgent::GetClientIP(DWORD dwClient)` → [`GetClientIP`](../../symbols/26.md#sym-26595b18e5ce68b67297ea2233e227d878fc774d)
- [L591–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L591-L595) `USHORT CClientAgent::GetClientPort(DWORD dwClient)` → [`GetClientPort`](../../symbols/2a.md#sym-2aa173b3ce4abe0aca3b12168daa80eb9cd199b1)
- [L597–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L597-L601) `__time64_t CClientAgent::GetPremiumDate(DWORD dwClient)` → [`GetPremiumDate`](../../symbols/88.md#sym-88820c98eaf1a691e400212135e0b4c91c562cf2)
- [L603–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L603-L607) `void CClientAgent::SetPremiumDate(DWORD dwClient, __time64_t tTime)` → [`SetPremiumDate`](../../symbols/08.md#sym-086381124afde22ed983620e47a34c091c48fa16)
- [L609–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L609-L613) `__time64_t CClientAgent::GetChatBlockDate(DWORD dwClient)` → [`GetChatBlockDate`](../../symbols/24.md#sym-24486fa3fe43ea56cbc37341f5720be39a92dc1f)
- [L615–619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L615-L619) `void CClientAgent::SetChatBlockDate(DWORD dwClient, __time64_t tTime)` → [`SetChatBlockDate`](../../symbols/8a.md#sym-8a97df9c70cfbe44bd6b26e6279a149b8f2b78d8)
- [L621–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L621-L625) `void CClientAgent::KorSetUUID( DWORD dwClient, const TCHAR* szUUID )` → [`KorSetUUID`](../../symbols/cc.md#sym-cc510bd107e51ddad5d4a35186f9cb0390367e88)
- [L627–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L627-L631) `TCHAR* CClientAgent::KorGetUUID( DWORD dwClient )` → [`KorGetUUID`](../../symbols/7a.md#sym-7ad047d2fb181c2b4174ca6cdd1e178ca865fef6)
- [L633–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L633-L637) `void CClientAgent::JPSetUUID( DWORD dwClient, const TCHAR* szUUID )` → [`JPSetUUID`](../../symbols/99.md#sym-999ee86086c779cafea962f42e785c30cbceb650)
- [L639–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L639-L643) `TCHAR* CClientAgent::JPGetUUID( DWORD dwClient )` → [`JPGetUUID`](../../symbols/e6.md#sym-e6d741d4fe9a4c1ab24778929666e000ac9069e0)
- [L645–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L645-L649) `void CClientAgent::GspSetUUID( DWORD dwClient, const TCHAR* szUUID )` → [`GspSetUUID`](../../symbols/f9.md#sym-f94c9622bb022c5429cf21c82e14c3964814af9e)
- [L651–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L651-L655) `TCHAR* CClientAgent::GspGetUUID( DWORD dwClient )` → [`GspGetUUID`](../../symbols/4d.md#sym-4d8787447d27b64bfd21f56c6c73f8aa677d01f2)
- [L657–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L657-L661) `void CClientAgent::SetEncKey( DWORD dwClient, const TCHAR* szEncKey )` → [`SetEncKey`](../../symbols/8b.md#sym-8bab9fc5d5d7158d3aedb01fecca287178c0af61)
- [L663–667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L663-L667) `TCHAR* CClientAgent::GetEncKey( DWORD dwClient )` → [`GetEncKey`](../../symbols/7b.md#sym-7b579364e8a724eedd3e7a29fd8565ec29ae71f0)
- [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L669-L673) `void CClientAgent::TerraSetDecodedTID( DWORD dwClient, const TCHAR* szDecodedTID )` → [`TerraSetDecodedTID`](../../symbols/60.md#sym-60c81a898d70246123ca03a718d3967d5df0dec6)
- [L675–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L675-L679) `TCHAR* CClientAgent::TerraGetDecodedTID( DWORD dwClient )` → [`TerraGetDecodedTID`](../../symbols/5c.md#sym-5c2ccf72398d25ce13ffe6130235dc57f1d92d07)
- [L681–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L681-L685) `void CClientAgent::SetChannel(DWORD dwClient, int nChannel)` → [`SetChannel`](../../symbols/5d.md#sym-5d460d6641fd3e53a8bb834e5f4d31a26dff0bea)
- [L687–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L687-L691) `int CClientAgent::GetChannel(DWORD dwClient)` → [`GetChannel`](../../symbols/9c.md#sym-9c4fab34e14762e3a359b7f2e8e07ccc9d4bccba)
- [L693–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L693-L697) `bool CClientAgent::IsAccountPass(DWORD dwClient) // 계정 인증(login) 통과하였는지 점검.` → [`IsAccountPass`](../../symbols/11.md#sym-1170544aa92547da3a34d868643a453f64e0929b)
- [L699–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L699-L703) `void CClientAgent::SetAccountPass (DWORD dwClient, bool bPASS) // 계정 인증(login) 통과 설정.` → [`SetAccountPass`](../../symbols/41.md#sym-414c74dd407020a300d72b8d747697f6512bf57a)
- [L706–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L706-L710) `bool CClientAgent::IsAccountPassing(DWORD dwClient)` → [`IsAccountPassing`](../../symbols/ef.md#sym-efc7c0a93c87f283507c1a038f8086ae8f184659)
- [L713–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L713-L717) `void CClientAgent::SetAccountPassing(DWORD dwClient, bool bPassing)` → [`SetAccountPassing`](../../symbols/bf.md#sym-bf1c9cbd60ee149c5d639af726bcf1d9a3b93f47)
- [L722–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L722-L726) `void CClientAgent::IncLoginAttempt(DWORD dwClient)` → [`IncLoginAttempt`](../../symbols/d9.md#sym-d9c522050b3a99be7c80d4dd25a750142bf0ed75)
- [L729–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L729-L733) `WORD CClientAgent::GetLoginAttempt(DWORD dwClient)` → [`GetLoginAttempt`](../../symbols/82.md#sym-82439f04eff4e4b09565889c53a3a6724549415e)
- [L740–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L740-L744) `void CClientAgent::ThaiSetFlag (DWORD dwClient, WORD wFlag)` → [`ThaiSetFlag`](../../symbols/a3.md#sym-a31a3b6beb1895afea08680830d65a1276593c0c)
- [L746–750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L746-L750) `WORD CClientAgent::ThaiGetFlag (DWORD dwClient)` → [`ThaiGetFlag`](../../symbols/99.md#sym-999ede4bc45fe076e365330bde1219e2ae972731)
- [L752–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L752-L756) `void CClientAgent::ThaiSetTodayPlayTime (DWORD dwClient, WORD wMinutes)` → [`ThaiSetTodayPlayTime`](../../symbols/09.md#sym-0990407340af69f4b822e3f9ca3d1e6388f5de6a)
- [L758–768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L758-L768) `bool CClientAgent::ThaiIs3HourOver (DWORD dwClient, CTime& currentTime)` → [`ThaiIs3HourOver`](../../symbols/52.md#sym-52759e7aa582cc7e6f1ed72590a6f58b90a8a009)
- [L770–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L770-L779) `void CClientAgent::SaveFreeSlot()` → [`SaveFreeSlot`](../../symbols/18.md#sym-18e527fc1c3678ef1e087a6910ba872c6bd14acb)
- [L920–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L920-L924) `bool CClientAgent::IsRegister(DWORD dwClient)` → [`IsRegister`](../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L927–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L927-L931) `void CClientAgent::SetRegister(DWORD dwClient, bool bSet )` → [`SetRegister`](../../symbols/51.md#sym-5196904c01b2acc2c85148d344be5f2b79ae50c6)
- [L934–938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L934-L938) `bool CClientAgent::IsRegisterWait(DWORD dwClient)` → [`IsRegisterWait`](../../symbols/51.md#sym-5141a230a891bf9769ac07b5a92b7279684e7213)
- [L941–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L941-L945) `void CClientAgent::SetRegisterWait(DWORD dwClient, bool bSet )` → [`SetRegisterWait`](../../symbols/fe.md#sym-fe8186588ac8d05faadd3c1eb10705cc2fa65e11)


### CClientAgent::CClientAgent — [L25–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L25-L38)

`CClientAgent::CClientAgent( int nMaxClient, COverlapped* pSendIOCP, COverlapped* pRecvIOCP, HANDLE hIOServer ) : CClientManager( nMaxClient, pSendIOCP, pRecvIOCP, hIOServer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L36) **assignment_expression** `m_pField = NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L37) **assignment_expression** `m_pField = new CNetUser[m_nMaxClient]`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L37) **new_expression** `new CNetUser[m_nMaxClient]`


### CClientAgent::~CClientAgent — [L40–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L40-L49)

`CClientAgent::~CClientAgent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L42) **binary_expression** `m_pField != NULL`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L42) **if_statement** `if (m_pField != NULL)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L44) **call_expression** `LockOn()`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L45) **delete_expression** `delete[] m_pField`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L46) **assignment_expression** `m_pField = NULL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L47) **call_expression** `LockOff()`


### CClientAgent::SetAcceptedClient — [L51–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L51-L62)

`int CClientAgent::SetAcceptedClient(DWORD dwClient, SOCKET sSocket)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L53) **binary_expression** `CClientManager::SetAcceptedClient(dwClient, sSocket) == NET_OK`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L53) **call_expression** `CClientManager::SetAcceptedClient(dwClient, sSocket)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L53) **if_statement** `if (CClientManager::SetAcceptedClient(dwClient, sSocket) == NET_OK)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L55) **call_expression** `m_pClient[dwClient].SetSlotAgentClient(dwClient)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L56) **return_statement** `return NET_OK;`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L60) **return_statement** `return NET_ERROR;`


### CClientAgent::ConnectFieldServer — [L66–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L66-L125)

`int CClientAgent::ConnectFieldServer( DWORD dwClient, int nFieldServer, DWORD dwGaeaID, int nServerChannel )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L72) **binary_expression** `nServerChannel < 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L72) **binary_expression** `nServerChannel < 0 \|\| nServerChannel >= MAX_CHANNEL_NUMBER`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L72) **binary_expression** `nServerChannel >= MAX_CHANNEL_NUMBER`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L72) **if_statement** `if (nServerChannel < 0 \|\| nServerChannel >= MAX_CHANNEL_NUMBER)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L74) **call_expression** `CConsoleMessage::GetInstance()`
- [L74–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L74-L76) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nServerChannel )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L75) **call_expression** `_T("<string>")`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L77) **return_statement** `return NET_ERROR;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L80) **init_declarator** `* pField = NULL`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L81) **init_declarator** `dwSlot = 0`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L82) **init_declarator** `nRetCode=0`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L84) **binary_expression** `dwClient > (DWORD) m_nMaxClient`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L84) **cast_expression** `(DWORD) m_nMaxClient`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L84) **if_statement** `if (dwClient > (DWORD) m_nMaxClient)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L85) **assignment_expression** `dwSlot = dwClient-m_nMaxClient`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L85) **binary_expression** `dwClient-m_nMaxClient`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L87) **assignment_expression** `dwSlot = dwClient`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L89) **call_expression** `m_pField[dwSlot].IsOnline()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L89) **if_statement** `if (m_pField[dwSlot].IsOnline())`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L91) **call_expression** `m_pField[dwSlot].CloseClient()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L94) **assignment_expression** `pField = CCfg::GetInstance()->GetFieldServer(nFieldServer, nServerChannel)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L94) **call_expression** `CCfg::GetInstance()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L94) **call_expression** `CCfg::GetInstance()->GetFieldServer(nFieldServer, nServerChannel)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L96) **binary_expression** `pField == NULL`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L96) **if_statement** `if (pField == NULL)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L98) **call_expression** `CConsoleMessage::GetInstance()`
- [L98–101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L98-L101) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nFieldServer, nServerChannel )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L99) **call_expression** `_T("<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L102) **return_statement** `return NET_ERROR;`
- [L105–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L105-L110) **assignment_expression** `nRetCode = ConnectFieldServer( dwClient, (unsigned long) pField->ulServerIP, pField->nServicePort, dwGaeaID, nServerChannel )`
- [L105–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L105-L110) **call_expression** `ConnectFieldServer( dwClient, (unsigned long) pField->ulServerIP, pField->nServicePort, dwGaeaID, nServerChannel )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L107) **cast_expression** `(unsigned long) pField->ulServerIP`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L111) **binary_expression** `nRetCode == NET_OK`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L111) **if_statement** `if (nRetCode == NET_OK)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L113) **return_statement** `return NET_OK;`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L117) **call_expression** `CConsoleMessage::GetInstance()`
- [L117–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L117-L122) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClient, pField->ulServerIP, pField->nServicePort, dwGaeaID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L118) **call_expression** `_T("<string>")`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L123) **return_statement** `return NET_ERROR;`


### CClientAgent::ConnectFieldServer — [L127–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L127-L246)

`int CClientAgent::ConnectFieldServer(DWORD dwClient, unsigned long lServerIP, int nPort, DWORD dwGaeaID, int nServerChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L129) **init_declarator** `nRetCode = 0`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L132) **binary_expression** `dwClient + m_nMaxClient`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L132) **init_declarator** `dwClientNum = dwClient + m_nMaxClient`
- [L134–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L134-L140) **assignment_expression** `fSocket = ::WSASocket( PF_INET, SOCK_STREAM, IPPROTO_TCP, NULL, 0, WSA_FLAG_OVERLAPPED )`
- [L134–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L134-L140) **call_expression** `::WSASocket( PF_INET, SOCK_STREAM, IPPROTO_TCP, NULL, 0, WSA_FLAG_OVERLAPPED )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L141) **binary_expression** `fSocket == INVALID_SOCKET`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L141) **if_statement** `if (fSocket == INVALID_SOCKET)`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L143) **call_expression** `CConsoleMessage::GetInstance()`
- [L143–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L143-L145) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), ::WSAGetLastError())`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L144) **call_expression** `_T("<string>")`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L145) **call_expression** `::WSAGetLastError()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L146) **return_statement** `return NET_ERROR;`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L174) **call_expression** `::SecureZeroMemory(&inAddr, sizeof(SOCKADDR_IN))`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L174) **sizeof_expression** `sizeof(SOCKADDR_IN)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L175) **assignment_expression** `inAddr.sin_family = AF_INET`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L176) **assignment_expression** `inAddr.sin_port = ::htons((u_short) nPort)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L176) **call_expression** `::htons((u_short) nPort)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L176) **cast_expression** `(u_short) nPort`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L177) **assignment_expression** `inAddr.sin_addr.s_addr = lServerIP`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L180) **assignment_expression** `nRetCode = ::connect(fSocket, (sockaddr *) &inAddr, sizeof(SOCKADDR_IN))`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L180) **call_expression** `::connect(fSocket, (sockaddr *) &inAddr, sizeof(SOCKADDR_IN))`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L180) **cast_expression** `(sockaddr *) &inAddr`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L180) **sizeof_expression** `sizeof(SOCKADDR_IN)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L181) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L181) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L183) **call_expression** `CConsoleMessage::GetInstance()`
- [L183–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L183-L185) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), ::WSAGetLastError())`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L184) **call_expression** `_T("<string>")`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L185) **call_expression** `::WSAGetLastError()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L186) **call_expression** `::closesocket(fSocket)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L187) **return_statement** `return NET_ERROR;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L190) **init_declarator** `IOData = NULL`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L191) **init_declarator** `dwRcvBytes = 0`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L192) **init_declarator** `Flags = 0`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L193) **init_declarator** `hRetCode = NULL`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L195) **cast_expression** `(HANDLE) fSocket`
- [L195–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L195-L198) **assignment_expression** `hRetCode = ::CreateIoCompletionPort((HANDLE) fSocket, m_hIOServer, (DWORD) dwClientNum, 0)`
- [L195–198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L195-L198) **call_expression** `::CreateIoCompletionPort((HANDLE) fSocket, m_hIOServer, (DWORD) dwClientNum, 0)`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L197) **cast_expression** `(DWORD) dwClientNum`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L200) **binary_expression** `hRetCode == NULL`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L200) **if_statement** `if (hRetCode == NULL )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L202) **call_expression** `CConsoleMessage::GetInstance()`
- [L202–203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L202-L203) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"))`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L203) **call_expression** `_T("<string>")`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L204) **call_expression** `::closesocket(fSocket)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L205) **return_statement** `return NET_ERROR;`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L211) **assignment_expression** `dwRcvBytes = sizeof(NET_MSG_GENERIC)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L211) **sizeof_expression** `sizeof(NET_MSG_GENERIC)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L213) **assignment_expression** `IOData = (LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_RECV_POSTED)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L213) **call_expression** `GetFreeOverIO(NET_RECV_POSTED)`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L213) **cast_expression** `(LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_RECV_POSTED)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L215) **binary_expression** `IOData == NULL`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L215) **if_statement** `if (IOData == NULL)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L215) **return_statement** `return NET_ERROR;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L218) **assignment_expression** `IOData->dwRcvBytes = 0`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L219) **assignment_expression** `IOData->dwTotalBytes = dwRcvBytes`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L221) **call_expression** `m_pField[dwClient].SetNetMode(NET_PACKET_HEAD)`
- [L223–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L223-L229) **call_expression** `::WSARecv(fSocket, &(IOData->DataBuf), 1, &dwRcvBytes, &Flags , &(IOData->Overlapped), NULL)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L232) **call_expression** `m_pField[dwClient].SetAcceptedClient (fSocket)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L233) **call_expression** `m_pField[dwClient].SetGaeaID (dwGaeaID)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L235) **call_expression** `m_pField[dwClient].SetSlotAgentClient(dwClient)`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L236) **call_expression** `m_pField[dwClient].SetSlotAgentField (dwClient)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L237) **call_expression** `m_pField[dwClient].SetSlotType (NET_SLOT_FIELD)`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L238) **call_expression** `m_pField[dwClient].SetChannel (nServerChannel)`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L240) **call_expression** `m_pClient[dwClient].SetSlotAgentClient(dwClient)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L241) **call_expression** `m_pClient[dwClient].SetSlotAgentField (dwClient)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L242) **call_expression** `m_pClient[dwClient].SetSlotType (NET_SLOT_CLIENT)`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L243) **call_expression** `m_pClient[dwClient].SetChannel (nServerChannel)`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L245) **return_statement** `return NET_OK;`


### CClientAgent::CloseField — [L250–281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L250-L281)

`int CClientAgent::CloseField( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L253) **init_declarator** `nResult = 0`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L254) **call_expression** `LockOn()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L256) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L256) **cast_expression** `(DWORD) m_nMaxClient`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L256) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L258) **assignment_expression** `dwClient = (DWORD) (dwClient - m_nMaxClient )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L258) **binary_expression** `dwClient - m_nMaxClient`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L258) **call_expression** `(DWORD) (dwClient - m_nMaxClient )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L262) **call_expression** `IPRemoveClient( m_pField[dwClient].GetIP(), dwClient )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L262) **call_expression** `m_pField[dwClient].GetIP()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L277) **assignment_expression** `nResult = m_pField[dwClient].CloseClient()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L277) **call_expression** `m_pField[dwClient].CloseClient()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L278) **call_expression** `LockOff()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L280) **return_statement** `return nResult;`


### CClientAgent::GetFieldSocket — [L283–286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L283-L286)

`SOCKET CClientAgent::GetFieldSocket(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L285) **call_expression** `m_pField[dwClient].GetSOCKET()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L285) **return_statement** `return m_pField[dwClient].GetSOCKET();`


### CClientAgent::SendClientFinal — [L288–305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L288-L305)

`void CClientAgent::SendClientFinal()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L290) **call_expression** `CClientManager::SendClientFinal()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L292) **init_declarator** `dwSendSize = 0`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L294) **binary_expression** `dwClient < (DWORD) m_nMaxClient`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L294) **cast_expression** `(DWORD) m_nMaxClient`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L294) **for_statement** `for (DWORD dwClient=0; dwClient < (DWORD) m_nMaxClient; ++dwClient)`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L294) **init_declarator** `dwClient=0`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L294) **update_expression** `++dwClient`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L296) **assignment_expression** `dwSendSize = m_pField[dwClient].getSendSize()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L296) **call_expression** `m_pField[dwClient].getSendSize()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L297) **binary_expression** `dwSendSize > 0`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L297) **if_statement** `if (dwSendSize > 0)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L300) **update_expression** `m_dwOutCompressCount++`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L301) **assignment_expression** `m_dwOutCompressSize += dwSendSize`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L302) **call_expression** `SendClient2(dwClient, m_pField[dwClient].getSendBuffer())`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L302) **call_expression** `m_pField[dwClient].getSendBuffer()`


### CClientAgent::Send — [L307–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L307-L318)

`int CClientAgent::Send(DWORD dwClient, LPVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L309) **call_expression** `ASSERT(pBuffer)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L310) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L310) **cast_expression** `(DWORD) m_nMaxClient`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L310) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L312) **call_expression** `SendField(dwClient, pBuffer)`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L312) **return_statement** `return SendField(dwClient, pBuffer);`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L316) **call_expression** `SendClient(dwClient, pBuffer)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L316) **return_statement** `return SendClient(dwClient, pBuffer);`


### CClientAgent::Send — [L320–331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L320-L331)

`int CClientAgent::Send(DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L322) **call_expression** `ASSERT(PerIoData)`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L323) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L323) **cast_expression** `(DWORD) m_nMaxClient`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L323) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L325) **call_expression** `SendField(dwClient, PerIoData, dwSize)`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L325) **return_statement** `return SendField(dwClient, PerIoData, dwSize);`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L329) **call_expression** `SendClient2(dwClient, PerIoData, dwSize)`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L329) **return_statement** `return SendClient2(dwClient, PerIoData, dwSize);`


### CClientAgent::SendField — [L333–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L333-L374)

`int CClientAgent::SendField(DWORD dwClient, LPVOID pBuffer)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L335) **binary_expression** `pBuffer == NULL`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L335) **if_statement** `if (pBuffer == NULL)`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L335) **return_statement** `return NET_ERROR;`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L337) **init_declarator** `pIoWrite = NULL`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L339) **init_declarator** `dwSndBytes = 0`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L341) **call_expression** `assert(pBuffer)`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L343) **cast_expression** `(NET_MSG_GENERIC*) pBuffer`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L343) **init_declarator** `* nmg = (NET_MSG_GENERIC*) pBuffer`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L345) **binary_expression** `nmg == NULL`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L345) **if_statement** `if (nmg == NULL)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L347) **call_expression** `CConsoleMessage::GetInstance()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L347) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L348) **return_statement** `return 0;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L351) **assignment_expression** `dwSndBytes = nmg->dwSize`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L352) **update_expression** `m_dwOutPacketCount++`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L353) **assignment_expression** `m_dwOutPacketSize += dwSndBytes`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L355) **binary_expression** `dwSndBytes > NET_DATA_BUFSIZE`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L355) **if_statement** `if (dwSndBytes > NET_DATA_BUFSIZE)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L357) **call_expression** `CConsoleMessage::GetInstance()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L357) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", dwClient)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L358) **return_statement** `return NET_ERROR;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L362) **assignment_expression** `pIoWrite = (LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_SEND_POSTED)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L362) **call_expression** `GetFreeOverIO(NET_SEND_POSTED)`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L362) **cast_expression** `(LPPER_IO_OPERATION_DATA) GetFreeOverIO(NET_SEND_POSTED)`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L363) **binary_expression** `pIoWrite == NULL`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L363) **if_statement** `if (pIoWrite == NULL)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L365) **return_statement** `return NET_ERROR;`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L369) **call_expression** `::CopyMemory(pIoWrite->Buffer, nmg, dwSndBytes)`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L370) **assignment_expression** `pIoWrite->dwTotalBytes = dwSndBytes`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L371) **call_expression** `SendField(dwClient, pIoWrite, dwSndBytes)`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L371) **return_statement** `return SendField(dwClient, pIoWrite, dwSndBytes);`


### CClientAgent::SendField — [L378–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L378-L453)

`int CClientAgent::SendField( DWORD dwClient, LPPER_IO_OPERATION_DATA PerIoData, DWORD dwSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L386) **init_declarator** `nRetCode = 0`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L387) **init_declarator** `dwFlags = 0`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L388) **init_declarator** `dwSndSize = dwSize`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L390) **assignment_expression** `PerIoData->OperationType = NET_SEND_POSTED`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L391) **assignment_expression** `PerIoData->DataBuf.len = static_cast<u_long> (dwSize)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L391) **call_expression** `static_cast<u_long> (dwSize)`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L393) **binary_expression** `dwClient < (DWORD) m_nMaxClient`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L393) **cast_expression** `(DWORD) m_nMaxClient`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L393) **if_statement** `if (dwClient < (DWORD) m_nMaxClient)`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L395) **call_expression** `ReleaseOperationData(PerIoData)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L396) **return_statement** `return NET_ERROR;`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L399) **binary_expression** `dwClient-m_nMaxClient`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L399) **call_expression** `GetFieldSocket(dwClient-m_nMaxClient)`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L399) **init_declarator** `sSocket = GetFieldSocket(dwClient-m_nMaxClient)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L401) **binary_expression** `sSocket == INVALID_SOCKET`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L401) **if_statement** `if (sSocket == INVALID_SOCKET)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L403) **binary_expression** `(dwClient-m_nMaxClient) >= NET_RESERVED_SLOT`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L403) **binary_expression** `dwClient-m_nMaxClient`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L403) **if_statement** `if ( (dwClient-m_nMaxClient) >= NET_RESERVED_SLOT)`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L405) **call_expression** `CConsoleMessage::GetInstance()`
- [L405–407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L405-L407) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClient-m_nMaxClient )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L406) **call_expression** `_T("<string>")`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L407) **binary_expression** `dwClient-m_nMaxClient`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L409) **call_expression** `ReleaseOperationData(PerIoData)`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L410) **return_statement** `return NET_ERROR;`
- [L412–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L412-L419) **assignment_expression** `nRetCode = ::WSASend( sSocket, &(PerIoData->DataBuf), 1, &dwSndSize, dwFlags, &(PerIoData->Overlapped), NULL )`
- [L412–419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L412-L419) **call_expression** `::WSASend( sSocket, &(PerIoData->DataBuf), 1, &dwSndSize, dwFlags, &(PerIoData->Overlapped), NULL )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L421) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L421) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L423) **assignment_expression** `nRetCode = ::WSAGetLastError()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L423) **call_expression** `::WSAGetLastError()`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L424) **binary_expression** `nRetCode != WSA_IO_PENDING`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L424) **if_statement** `if (nRetCode != WSA_IO_PENDING) // WSA_IO_PENDING is not error.`
- [L428–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L428-L432) **call_expression** `::PostQueuedCompletionStatus( m_hIOServer, 0, dwClient, &PerIoData->Overlapped )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L433) **binary_expression** `nSendFieldError < 100`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L433) **if_statement** `if (nSendFieldError < 100)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L435) **cast_expression** `(NET_MSG_GENERIC*) PerIoData->Buffer`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L435) **init_declarator** `* pMsg = (NET_MSG_GENERIC*) PerIoData->Buffer`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L437) **binary_expression** `(pMsg != NULL) && (pMsg->nType > 0)`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L437) **binary_expression** `pMsg != NULL`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L437) **binary_expression** `pMsg->nType > 0`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L437) **if_statement** `if ( (pMsg != NULL) && (pMsg->nType > 0) )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L439) **call_expression** `CConsoleMessage::GetInstance()`
- [L439–443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L439-L443) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), dwClient, nRetCode, pMsg->nType )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L440) **call_expression** `_T("<string>")`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L444) **update_expression** `nSendFieldError++`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L447) **return_statement** `return NET_ERROR;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L452) **return_statement** `return NET_OK;`


### CClientAgent::addRcvMsg — [L455–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L455-L468)

`int CClientAgent::addRcvMsg(DWORD dwClient, void* pMsg, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L457) **call_expression** `ASSERT(pMsg)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L458) **binary_expression** `dwSize > NET_DATA_BUFSIZE`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L458) **if_statement** `if (dwSize > NET_DATA_BUFSIZE)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L458) **return_statement** `return NET_ERROR;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L461) **update_expression** `m_dwInPacketCount++`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L462) **assignment_expression** `m_dwInPacketSize += dwSize`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L464) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L464) **cast_expression** `(DWORD) m_nMaxClient`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L464) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L465) **binary_expression** `dwClient-m_nMaxClient`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L465) **call_expression** `m_pField[dwClient-m_nMaxClient].addRcvMsg(pMsg, dwSize)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L465) **return_statement** `return m_pField[dwClient-m_nMaxClient].addRcvMsg(pMsg, dwSize);`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L467) **call_expression** `m_pClient[dwClient].addRcvMsg(pMsg, dwSize)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L467) **return_statement** `return m_pClient[dwClient].addRcvMsg(pMsg, dwSize);`


### CClientAgent::ResetRcvBuffer — [L470–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L470-L474)

`void CClientAgent::ResetRcvBuffer(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L472) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L472) **binary_expression** `dwClient-m_nMaxClient`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L472) **call_expression** `m_pField[dwClient-m_nMaxClient].ResetRcvBuffer()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L472) **cast_expression** `(DWORD) m_nMaxClient`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L472) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L473) **call_expression** `m_pClient[dwClient].ResetRcvBuffer()`


### CClientAgent::getRcvMsg — [L476–482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L476-L482)

`void* CClientAgent::getRcvMsg(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **binary_expression** `dwClient-m_nMaxClient`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **call_expression** `m_pField[dwClient-m_nMaxClient].getRcvMsg(FALSE)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **cast_expression** `(DWORD) m_nMaxClient`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L479) **return_statement** `return m_pField[dwClient-m_nMaxClient].getRcvMsg(FALSE);`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L481) **binary_expression** `dwClient<NET_RESERVED_SLOT`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L481) **call_expression** `m_pClient[dwClient].getRcvMsg(dwClient<NET_RESERVED_SLOT ? FALSE : TRUE)`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L481) **conditional_expression** `dwClient<NET_RESERVED_SLOT ? FALSE : TRUE`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L481) **return_statement** `return m_pClient[dwClient].getRcvMsg(dwClient<NET_RESERVED_SLOT ? FALSE : TRUE);`


### CClientAgent::GetSocket — [L494–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L494-L498)

`SOCKET CClientAgent::GetSocket(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **binary_expression** `dwClient-m_nMaxClient`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **call_expression** `m_pField [dwClient-m_nMaxClient].GetSOCKET()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **cast_expression** `(DWORD) m_nMaxClient`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetSOCKET();`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L497) **call_expression** `m_pClient[dwClient].GetSOCKET()`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L497) **return_statement** `return m_pClient[dwClient].GetSOCKET();`


### CClientAgent::GetCurrentClientNumber — [L500–503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L500-L503)

`int CClientAgent::GetCurrentClientNumber(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L502) **binary_expression** `m_nMaxClient - (int) m_deqSleepCID.size()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L502) **binary_expression** `m_nMaxClient - (int) m_deqSleepCID.size() - NET_RESERVED_SLOT`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L502) **call_expression** `m_deqSleepCID.size()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L502) **cast_expression** `(int) m_deqSleepCID.size()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L502) **return_statement** `return m_nMaxClient - (int) m_deqSleepCID.size() - NET_RESERVED_SLOT;`


### CClientAgent::SetHeartBeat — [L505–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L505-L509)

`void CClientAgent::SetHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L507) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L507) **binary_expression** `dwClient-m_nMaxClient`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L507) **call_expression** `m_pField[dwClient-m_nMaxClient].SetHeartBeat()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L507) **cast_expression** `(DWORD) m_nMaxClient`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L507) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L508) **call_expression** `m_pClient[dwClient].SetHeartBeat()`


### CClientAgent::ResetHeartBeat — [L511–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L511-L515)

`void CClientAgent::ResetHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L513) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L513) **binary_expression** `dwClient-m_nMaxClient`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L513) **call_expression** `m_pField[dwClient-m_nMaxClient].ResetHeartBeat()`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L513) **cast_expression** `(DWORD) m_nMaxClient`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L513) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L514) **call_expression** `m_pClient[dwClient].ResetHeartBeat()`


### CClientAgent::CheckHeartBeat — [L517–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L517-L521)

`bool CClientAgent::CheckHeartBeat(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **binary_expression** `dwClient-m_nMaxClient`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **call_expression** `m_pField[dwClient-m_nMaxClient].CheckHeartBeat()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **cast_expression** `(DWORD) m_nMaxClient`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519) **return_statement** `return m_pField[dwClient-m_nMaxClient].CheckHeartBeat();`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L520) **call_expression** `m_pClient[dwClient].CheckHeartBeat()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L520) **return_statement** `return m_pClient[dwClient].CheckHeartBeat();`


### CClientAgent::IsOnline — [L555–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L555-L559)

`bool CClientAgent::IsOnline(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **binary_expression** `dwClient-m_nMaxClient`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **call_expression** `m_pField[dwClient-m_nMaxClient].IsOnline()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **cast_expression** `(DWORD) m_nMaxClient`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557) **return_statement** `return m_pField[dwClient-m_nMaxClient].IsOnline();`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L558) **call_expression** `m_pClient[dwClient].IsOnline()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L558) **return_statement** `return m_pClient[dwClient].IsOnline();`


### CClientAgent::IsFieldOnline — [L561–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L561-L565)

`bool CClientAgent::IsFieldOnline(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **binary_expression** `dwClient-m_nMaxClient`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **call_expression** `m_pField[dwClient-m_nMaxClient].IsOnline()`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **cast_expression** `(DWORD) m_nMaxClient`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563) **return_statement** `return m_pField[dwClient-m_nMaxClient].IsOnline();`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L564) **call_expression** `m_pField[dwClient].IsOnline()`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L564) **return_statement** `return m_pField[dwClient].IsOnline();`


### CClientAgent::GetGaeaID — [L567–571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L567-L571)

`DWORD CClientAgent::GetGaeaID(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **binary_expression** `dwClient-m_nMaxClient`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **call_expression** `m_pField[dwClient-m_nMaxClient].GetGaeaID()`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **cast_expression** `(DWORD)m_nMaxClient`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569) **return_statement** `return m_pField[dwClient-m_nMaxClient].GetGaeaID();`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L570) **call_expression** `m_pClient[dwClient].GetGaeaID()`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L570) **return_statement** `return m_pClient[dwClient].GetGaeaID();`


### CClientAgent::GetChaNum — [L573–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L573-L577)

`int CClientAgent::GetChaNum(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **binary_expression** `dwClient-m_nMaxClient`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **call_expression** `m_pField[dwClient-m_nMaxClient].GetChaNum()`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **cast_expression** `(DWORD)m_nMaxClient`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575) **return_statement** `return m_pField[dwClient-m_nMaxClient].GetChaNum();`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L576) **call_expression** `m_pClient[dwClient].GetChaNum()`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L576) **return_statement** `return m_pClient[dwClient].GetChaNum();`


### CClientAgent::GetSlotType — [L579–583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L579-L583)

`DWORD CClientAgent::GetSlotType(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **binary_expression** `dwClient-m_nMaxClient`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **call_expression** `m_pField [dwClient-m_nMaxClient].GetSlotType()`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **cast_expression** `(DWORD)m_nMaxClient`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetSlotType();`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L582) **call_expression** `m_pClient[dwClient].GetSlotType()`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L582) **return_statement** `return m_pClient[dwClient].GetSlotType();`


### CClientAgent::GetClientIP — [L585–589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L585-L589)

`TCHAR* CClientAgent::GetClientIP(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **binary_expression** `dwClient-m_nMaxClient`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **call_expression** `m_pField [dwClient-m_nMaxClient].GetIP()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **cast_expression** `(DWORD)m_nMaxClient`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetIP();`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L588) **call_expression** `m_pClient[dwClient].GetIP()`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L588) **return_statement** `return m_pClient[dwClient].GetIP();`


### CClientAgent::GetClientPort — [L591–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L591-L595)

`USHORT CClientAgent::GetClientPort(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **binary_expression** `dwClient-m_nMaxClient`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **call_expression** `m_pField [dwClient-m_nMaxClient].GetPort()`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **cast_expression** `(DWORD)m_nMaxClient`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetPort();`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L594) **call_expression** `m_pClient[dwClient].GetPort()`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L594) **return_statement** `return m_pClient[dwClient].GetPort();`


### CClientAgent::GetPremiumDate — [L597–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L597-L601)

`__time64_t CClientAgent::GetPremiumDate(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **binary_expression** `dwClient-m_nMaxClient`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **call_expression** `m_pField [dwClient-m_nMaxClient].GetPremiumDate()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **cast_expression** `(DWORD)m_nMaxClient`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetPremiumDate();`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L600) **call_expression** `m_pClient[dwClient].GetPremiumDate()`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L600) **return_statement** `return m_pClient[dwClient].GetPremiumDate();`


### CClientAgent::SetPremiumDate — [L603–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L603-L607)

`void CClientAgent::SetPremiumDate(DWORD dwClient, __time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L605) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L605) **binary_expression** `dwClient-m_nMaxClient`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L605) **call_expression** `m_pField [dwClient-m_nMaxClient].SetPremiumDate(tTime)`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L605) **cast_expression** `(DWORD) m_nMaxClient`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L605) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L606) **call_expression** `m_pClient[dwClient].SetPremiumDate(tTime)`


### CClientAgent::GetChatBlockDate — [L609–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L609-L613)

`__time64_t CClientAgent::GetChatBlockDate(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **binary_expression** `dwClient > (DWORD)m_nMaxClient`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **binary_expression** `dwClient-m_nMaxClient`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **call_expression** `m_pField [dwClient-m_nMaxClient].GetChatBlockDate()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **cast_expression** `(DWORD)m_nMaxClient`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **if_statement** `if (dwClient > (DWORD)m_nMaxClient)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetChatBlockDate();`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L612) **call_expression** `m_pClient[dwClient].GetChatBlockDate()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L612) **return_statement** `return m_pClient[dwClient].GetChatBlockDate();`


### CClientAgent::SetChatBlockDate — [L615–619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L615-L619)

`void CClientAgent::SetChatBlockDate(DWORD dwClient, __time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L617) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L617) **binary_expression** `dwClient-m_nMaxClient`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L617) **call_expression** `m_pField [dwClient-m_nMaxClient].SetChatBlockDate(tTime)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L617) **cast_expression** `(DWORD) m_nMaxClient`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L617) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L618) **call_expression** `m_pClient[dwClient].SetChatBlockDate(tTime)`


### CClientAgent::KorSetUUID — [L621–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L621-L625)

`void CClientAgent::KorSetUUID( DWORD dwClient, const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623) **binary_expression** `dwClient-m_nMaxClient`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623) **call_expression** `m_pField [dwClient-m_nMaxClient].KorSetUUID( szUUID )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623) **cast_expression** `(DWORD) m_nMaxClient`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L624) **call_expression** `m_pClient[dwClient].KorSetUUID( szUUID )`


### CClientAgent::KorGetUUID — [L627–631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L627-L631)

`TCHAR* CClientAgent::KorGetUUID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **binary_expression** `dwClient-m_nMaxClient`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **call_expression** `m_pField [dwClient-m_nMaxClient].KorGetUUID()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **cast_expression** `(DWORD) m_nMaxClient`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629) **return_statement** `return m_pField [dwClient-m_nMaxClient].KorGetUUID();`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L630) **call_expression** `m_pClient[dwClient].KorGetUUID()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L630) **return_statement** `return m_pClient[dwClient].KorGetUUID();`


### CClientAgent::JPSetUUID — [L633–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L633-L637)

`void CClientAgent::JPSetUUID( DWORD dwClient, const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635) **binary_expression** `dwClient-m_nMaxClient`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635) **call_expression** `m_pField [dwClient-m_nMaxClient].JPSetUUID( szUUID )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635) **cast_expression** `(DWORD) m_nMaxClient`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L636) **call_expression** `m_pClient[dwClient].JPSetUUID( szUUID )`


### CClientAgent::JPGetUUID — [L639–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L639-L643)

`TCHAR* CClientAgent::JPGetUUID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **binary_expression** `dwClient-m_nMaxClient`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **call_expression** `m_pField [dwClient-m_nMaxClient].JPGetUUID()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **cast_expression** `(DWORD) m_nMaxClient`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641) **return_statement** `return m_pField [dwClient-m_nMaxClient].JPGetUUID();`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L642) **call_expression** `m_pClient[dwClient].JPGetUUID()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L642) **return_statement** `return m_pClient[dwClient].JPGetUUID();`


### CClientAgent::GspSetUUID — [L645–649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L645-L649)

`void CClientAgent::GspSetUUID( DWORD dwClient, const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647) **binary_expression** `dwClient-m_nMaxClient`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647) **call_expression** `m_pField [dwClient-m_nMaxClient].GspSetUUID( szUUID )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647) **cast_expression** `(DWORD) m_nMaxClient`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L648) **call_expression** `m_pClient[dwClient].GspSetUUID( szUUID )`


### CClientAgent::GspGetUUID — [L651–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L651-L655)

`TCHAR* CClientAgent::GspGetUUID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **binary_expression** `dwClient-m_nMaxClient`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **call_expression** `m_pField [dwClient-m_nMaxClient].GspGetUUID()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **cast_expression** `(DWORD) m_nMaxClient`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653) **return_statement** `return m_pField [dwClient-m_nMaxClient].GspGetUUID();`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L654) **call_expression** `m_pClient[dwClient].GspGetUUID()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L654) **return_statement** `return m_pClient[dwClient].GspGetUUID();`


### CClientAgent::SetEncKey — [L657–661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L657-L661)

`void CClientAgent::SetEncKey( DWORD dwClient, const TCHAR* szEncKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L659) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L659) **cast_expression** `(DWORD) m_nMaxClient`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L659) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L659) **return_statement** `return;`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L660) **call_expression** `m_pClient[dwClient].SetEncKey( szEncKey )`


### CClientAgent::GetEncKey — [L663–667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L663-L667)

`TCHAR* CClientAgent::GetEncKey( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **binary_expression** `dwClient-m_nMaxClient`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **call_expression** `m_pField [dwClient-m_nMaxClient].GetEncKey()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **cast_expression** `(DWORD) m_nMaxClient`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetEncKey();`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L666) **call_expression** `m_pClient[dwClient].GetEncKey()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L666) **return_statement** `return m_pClient[dwClient].GetEncKey();`


### CClientAgent::TerraSetDecodedTID — [L669–673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L669-L673)

`void CClientAgent::TerraSetDecodedTID( DWORD dwClient, const TCHAR* szDecodedTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L671) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L671) **binary_expression** `dwClient-m_nMaxClient`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L671) **call_expression** `m_pField [dwClient-m_nMaxClient].TerraSetDecodedTID(szDecodedTID)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L671) **cast_expression** `(DWORD) m_nMaxClient`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L671) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L672) **call_expression** `m_pClient[dwClient].TerraSetDecodedTID(szDecodedTID)`


### CClientAgent::TerraGetDecodedTID — [L675–679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L675-L679)

`TCHAR* CClientAgent::TerraGetDecodedTID( DWORD dwClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **binary_expression** `dwClient-m_nMaxClient`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **call_expression** `m_pField [dwClient-m_nMaxClient].TerraGetDecodedTID()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **cast_expression** `(DWORD) m_nMaxClient`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L677) **return_statement** `return m_pField [dwClient-m_nMaxClient].TerraGetDecodedTID();`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L678) **call_expression** `m_pClient[dwClient].TerraGetDecodedTID()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L678) **return_statement** `return m_pClient[dwClient].TerraGetDecodedTID();`


### CClientAgent::SetChannel — [L681–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L681-L685)

`void CClientAgent::SetChannel(DWORD dwClient, int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L683) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L683) **binary_expression** `dwClient-m_nMaxClient`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L683) **call_expression** `m_pField [dwClient-m_nMaxClient].SetChannel(nChannel)`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L683) **cast_expression** `(DWORD) m_nMaxClient`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L683) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L684) **call_expression** `m_pClient[dwClient].SetChannel(nChannel)`


### CClientAgent::GetChannel — [L687–691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L687-L691)

`int CClientAgent::GetChannel(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **binary_expression** `dwClient-m_nMaxClient`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **call_expression** `m_pField [dwClient-m_nMaxClient].GetChannel()`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **cast_expression** `(DWORD) m_nMaxClient`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689) **return_statement** `return m_pField [dwClient-m_nMaxClient].GetChannel();`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L690) **call_expression** `m_pClient[dwClient].GetChannel()`
- [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L690) **return_statement** `return m_pClient[dwClient].GetChannel();`


### CClientAgent::IsAccountPass — [L693–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L693-L697)

`bool CClientAgent::IsAccountPass(DWORD dwClient) // 계정 인증(login) 통과하였는지 점검.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **binary_expression** `dwClient-m_nMaxClient`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **call_expression** `m_pClient[dwClient-m_nMaxClient].IsAccountPass()`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **cast_expression** `(DWORD) m_nMaxClient`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695) **return_statement** `return m_pClient[dwClient-m_nMaxClient].IsAccountPass();`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L696) **call_expression** `m_pClient[dwClient].IsAccountPass()`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L696) **return_statement** `return m_pClient[dwClient].IsAccountPass();`


### CClientAgent::SetAccountPass — [L699–703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L699-L703)

`void CClientAgent::SetAccountPass (DWORD dwClient, bool bPASS) // 계정 인증(login) 통과 설정.`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L701) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L701) **binary_expression** `dwClient-m_nMaxClient`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L701) **call_expression** `m_pClient[dwClient-m_nMaxClient].SetAccountPass(bPASS)`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L701) **cast_expression** `(DWORD) m_nMaxClient`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L701) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L702) **call_expression** `m_pClient[dwClient].SetAccountPass(bPASS)`


### CClientAgent::IsAccountPassing — [L706–710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L706-L710)

`bool CClientAgent::IsAccountPassing(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **binary_expression** `dwClient-m_nMaxClient`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **call_expression** `m_pClient[dwClient-m_nMaxClient].IsAccountPassing()`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **cast_expression** `(DWORD) m_nMaxClient`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708) **return_statement** `return m_pClient[dwClient-m_nMaxClient].IsAccountPassing();`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L709) **call_expression** `m_pClient[dwClient].IsAccountPassing()`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L709) **return_statement** `return m_pClient[dwClient].IsAccountPassing();`


### CClientAgent::SetAccountPassing — [L713–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L713-L717)

`void CClientAgent::SetAccountPassing(DWORD dwClient, bool bPassing)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L715) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L715) **binary_expression** `dwClient-m_nMaxClient`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L715) **call_expression** `m_pClient[dwClient-m_nMaxClient].SetAccountPassing(bPassing)`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L715) **cast_expression** `(DWORD) m_nMaxClient`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L715) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L716) **call_expression** `m_pClient[dwClient].SetAccountPassing(bPassing)`


### CClientAgent::IncLoginAttempt — [L722–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L722-L726)

`void CClientAgent::IncLoginAttempt(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724) **binary_expression** `dwClient-m_nMaxClient`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724) **call_expression** `m_pClient[dwClient-m_nMaxClient].IncLoginAttempt()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724) **cast_expression** `(DWORD) m_nMaxClient`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L725) **call_expression** `m_pClient[dwClient].IncLoginAttempt()`


### CClientAgent::GetLoginAttempt — [L729–733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L729-L733)

`WORD CClientAgent::GetLoginAttempt(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **binary_expression** `dwClient-m_nMaxClient`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **call_expression** `m_pClient[dwClient-m_nMaxClient].GetLoginAttempt()`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **cast_expression** `(DWORD) m_nMaxClient`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731) **return_statement** `return m_pClient[dwClient-m_nMaxClient].GetLoginAttempt();`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L732) **call_expression** `m_pClient[dwClient].GetLoginAttempt()`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L732) **return_statement** `return m_pClient[dwClient].GetLoginAttempt();`


### CClientAgent::ThaiSetFlag — [L740–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L740-L744)

`void CClientAgent::ThaiSetFlag (DWORD dwClient, WORD wFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L742) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L742) **binary_expression** `dwClient-m_nMaxClient`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L742) **call_expression** `m_pClient[dwClient-m_nMaxClient].ThaiSetFlag (wFlag)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L742) **cast_expression** `(DWORD) m_nMaxClient`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L742) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L743) **call_expression** `m_pClient[dwClient].ThaiSetFlag (wFlag)`


### CClientAgent::ThaiGetFlag — [L746–750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L746-L750)

`WORD CClientAgent::ThaiGetFlag (DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **binary_expression** `dwClient-m_nMaxClient`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **call_expression** `m_pClient[dwClient-m_nMaxClient].ThaiGetFlag()`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **cast_expression** `(DWORD) m_nMaxClient`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L748) **return_statement** `return m_pClient[dwClient-m_nMaxClient].ThaiGetFlag();`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L749) **call_expression** `m_pClient[dwClient].ThaiGetFlag()`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L749) **return_statement** `return m_pClient[dwClient].ThaiGetFlag();`


### CClientAgent::ThaiSetTodayPlayTime — [L752–756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L752-L756)

`void CClientAgent::ThaiSetTodayPlayTime (DWORD dwClient, WORD wMinutes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **binary_expression** `dwClient-m_nMaxClient`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **call_expression** `m_pClient[dwClient-m_nMaxClient].ThaiSetTodayPlayTime (wMinutes)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **cast_expression** `(DWORD) m_nMaxClient`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L754) **return_statement** `return m_pClient[dwClient-m_nMaxClient].ThaiSetTodayPlayTime (wMinutes);`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L755) **call_expression** `m_pClient[dwClient].ThaiSetTodayPlayTime (wMinutes)`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L755) **return_statement** `return m_pClient[dwClient].ThaiSetTodayPlayTime (wMinutes);`


### CClientAgent::ThaiIs3HourOver — [L758–768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L758-L768)

`bool CClientAgent::ThaiIs3HourOver (DWORD dwClient, CTime& currentTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L760) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L760) **cast_expression** `(DWORD) m_nMaxClient`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L760) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L762) **binary_expression** `dwClient-m_nMaxClient`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L762) **call_expression** `m_pClient[dwClient-m_nMaxClient].ThaiIs3HourOver(currentTime)`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L762) **return_statement** `return m_pClient[dwClient-m_nMaxClient].ThaiIs3HourOver(currentTime);`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L766) **call_expression** `m_pClient[dwClient].ThaiIs3HourOver(currentTime)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L766) **return_statement** `return m_pClient[dwClient].ThaiIs3HourOver(currentTime);`


### CClientAgent::SaveFreeSlot — [L770–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L770-L779)

`void CClientAgent::SaveFreeSlot()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L772) **call_expression** `_T("<string>")`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L772) **init_declarator** `SaveFile(_T("<string>"))`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L773) **call_expression** `LockOn()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **binary_expression** `nSize < (int) m_deqSleepCID.size()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **call_expression** `m_deqSleepCID.size()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **cast_expression** `(int) m_deqSleepCID.size()`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **for_statement** `for (int nSize=0; nSize < (int) m_deqSleepCID.size(); nSize++)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **init_declarator** `nSize=0`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L774) **update_expression** `nSize++`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L776) **call_expression** `SaveFile.Write(_T("<string>"), m_deqSleepCID[nSize])`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L776) **call_expression** `_T("<string>")`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L778) **call_expression** `LockOff()`


### CClientAgent::IsRegister — [L920–924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L920-L924)

`bool CClientAgent::IsRegister(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **binary_expression** `dwClient-m_nMaxClient`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **call_expression** `m_pClient[dwClient-m_nMaxClient].IsRegister()`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **cast_expression** `(DWORD) m_nMaxClient`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922) **return_statement** `return m_pClient[dwClient-m_nMaxClient].IsRegister();`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L923) **call_expression** `m_pClient[dwClient].IsRegister()`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L923) **return_statement** `return m_pClient[dwClient].IsRegister();`


### CClientAgent::SetRegister — [L927–931](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L927-L931)

`void CClientAgent::SetRegister(DWORD dwClient, bool bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L929) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L929) **binary_expression** `dwClient-m_nMaxClient`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L929) **call_expression** `m_pClient[dwClient-m_nMaxClient].SetRegister(bSet)`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L929) **cast_expression** `(DWORD) m_nMaxClient`
- [L929](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L929) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L930) **call_expression** `m_pClient[dwClient].SetRegister(bSet)`


### CClientAgent::IsRegisterWait — [L934–938](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L934-L938)

`bool CClientAgent::IsRegisterWait(DWORD dwClient)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **binary_expression** `dwClient-m_nMaxClient`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **call_expression** `m_pClient[dwClient-m_nMaxClient].IsRegisterWait()`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **cast_expression** `(DWORD) m_nMaxClient`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936) **return_statement** `return m_pClient[dwClient-m_nMaxClient].IsRegisterWait();`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L937) **call_expression** `m_pClient[dwClient].IsRegisterWait()`
- [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L937) **return_statement** `return m_pClient[dwClient].IsRegisterWait();`


### CClientAgent::SetRegisterWait — [L941–945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L941-L945)

`void CClientAgent::SetRegisterWait(DWORD dwClient, bool bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L943) **binary_expression** `dwClient >= (DWORD) m_nMaxClient`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L943) **binary_expression** `dwClient-m_nMaxClient`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L943) **call_expression** `m_pClient[dwClient-m_nMaxClient].SetRegisterWait(bSet)`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L943) **cast_expression** `(DWORD) m_nMaxClient`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L943) **if_statement** `if (dwClient >= (DWORD) m_nMaxClient)`
- [L944](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L944) **call_expression** `m_pClient[dwClient].SetRegisterWait(bSet)`


## Global, member initializer and inline expression evidence
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L376) **init_declarator** `nSendFieldError = 0`


## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L309), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L322), [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L457)
- [`CheckHeartBeat`](../../symbols/fb.md#sym-fbe46b1a4d956416793cf33eeb9962490c27836e): [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L519), [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L520)
- [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L91), [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L277)
- [`ConnectFieldServer`](../../symbols/b7.md#sym-b7c1dd50ce084936785ae3727941730e5cbf39ea): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L105)
- [`CopyMemory`](../../symbols/45.md#sym-458e48cc43019301684cc6e67f10d703219d3d8f): [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L369)
- [`CreateIoCompletionPort`](../../symbols/22.md#sym-228595d5f3fb0f2b57cfc5ee7b7c73b84205159d): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L195)
- [`DWORD`](../../symbols/c2.md#sym-c265d30d8d7b94595ee17c4acff00356cbe1e73a): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L258)
- [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610): [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L575), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L576)
- [`GetChannel`](../../symbols/9c.md#sym-9c4fab34e14762e3a359b7f2e8e07ccc9d4bccba): [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L689), [L690](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L690)
- [`GetChatBlockDate`](../../symbols/24.md#sym-24486fa3fe43ea56cbc37341f5720be39a92dc1f): [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L611), [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L612)
- [`GetEncKey`](../../symbols/7b.md#sym-7b579364e8a724eedd3e7a29fd8565ec29ae71f0): [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L665), [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L666)
- [`GetFieldServer`](../../symbols/08.md#sym-081bc427d4153d4dadeda8faf18786b171b9d16d): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L94)
- [`GetFieldSocket`](../../symbols/6d.md#sym-6df3669c262f1c4c7ee1aa7d27523dc9c9a3e369): [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L399)
- [`GetFreeOverIO`](../../symbols/c4.md#sym-c4bb8c0befc3bdb8388ca4d9a217faf08b2020c0): [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L213), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L362)
- [`GetGaeaID`](../../symbols/db.md#sym-dbd60313d02a743bf7156599e5688ad42a4ecdf4): [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L569), [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L570)
- [`GetIP`](../../symbols/ca.md#sym-ca275a9e32b2fd614039a4b1928e55e4819a8f56): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L262), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L587), [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L588)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L74), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L94), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L98), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L117), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L143), [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L183), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L202), [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L347), [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L357), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L405), [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L439)
- [`GetLoginAttempt`](../../symbols/82.md#sym-82439f04eff4e4b09565889c53a3a6724549415e): [L731](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L731), [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L732)
- [`GetPort`](../../symbols/33.md#sym-3348d16eeabe871df721df0f3b2cdc7cc79893cb): [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L593), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L594)
- [`GetPremiumDate`](../../symbols/88.md#sym-88820c98eaf1a691e400212135e0b4c91c562cf2): [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L599), [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L600)
- [`GetSOCKET`](../../symbols/7d.md#sym-7d2bdc29187eaef8938b1b8f0aae8549d6c1e2eb): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L285), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L496), [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L497)
- [`GetSlotType`](../../symbols/23.md#sym-23e63c821467a6ddd54b643f35e12854282ab9d3): [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L581), [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L582)
- [`GspGetUUID`](../../symbols/4d.md#sym-4d8787447d27b64bfd21f56c6c73f8aa677d01f2): [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L653), [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L654)
- [`GspSetUUID`](../../symbols/f9.md#sym-f94c9622bb022c5429cf21c82e14c3964814af9e): [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L647), [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L648)
- [`IPRemoveClient`](../../symbols/f6.md#sym-f649edc90e59b6efe412daa178610c96b7a11a19): [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L262)
- [`IncLoginAttempt`](../../symbols/d9.md#sym-d9c522050b3a99be7c80d4dd25a750142bf0ed75): [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L724), [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L725)
- [`IsAccountPass`](../../symbols/11.md#sym-1170544aa92547da3a34d868643a453f64e0929b): [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L695), [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L696)
- [`IsAccountPassing`](../../symbols/ef.md#sym-efc7c0a93c87f283507c1a038f8086ae8f184659): [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L708), [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L709)
- [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L89), [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L557), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L558), [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L563), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L564)
- [`IsRegister`](../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868): [L922](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L922), [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L923)
- [`IsRegisterWait`](../../symbols/51.md#sym-5141a230a891bf9769ac07b5a92b7279684e7213): [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L936), [L937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L937)
- [`JPGetUUID`](../../symbols/e6.md#sym-e6d741d4fe9a4c1ab24778929666e000ac9069e0): [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L641), [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L642)
- [`JPSetUUID`](../../symbols/99.md#sym-999ee86086c779cafea962f42e785c30cbceb650): [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L635), [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L636)
- [`KorGetUUID`](../../symbols/7a.md#sym-7ad047d2fb181c2b4174ca6cdd1e178ca865fef6): [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L629), [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L630)
- [`KorSetUUID`](../../symbols/cc.md#sym-cc510bd107e51ddad5d4a35186f9cb0390367e88): [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L623), [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L624)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L47), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L278), [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L778)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L44), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L254), [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L773)
- [`PostQueuedCompletionStatus`](../../symbols/41.md#sym-41d66e975a06a515d7786ac108ae71864805d20b): [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CClientAgent.cpp#L428)
