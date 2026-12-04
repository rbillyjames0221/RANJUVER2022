# RanSource/Lib_Network/s_CNetUser.cpp — part 1

[Back to file index](s_CNetUser.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L16) `s_CNetUser.h` — relative-exact: [RanSource/Lib_Network/s_CNetUser.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L17) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L18) `GLGaeaServer.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLGaeaServer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLGaeaServer.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L19) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L20) `s_CIPFilter.h` — relative-exact: [RanSource/Lib_Network/s_CIPFilter.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CIPFilter.h)


## Types, fields, declarations, enumerators and macros
- [L22–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L22-L23) **preproc_def** `#define new DEBUG_NEW`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L92) **declaration** `static int nCloseClientError = 0;`


## Conditional compilation and directives
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L21) `#ifdef _DEBUG`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L22) `#define new DEBUG_NEW`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L23) `#endif`


## Function list
- [L25–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L25-L33) `CNetUser::CNetUser() : m_pSendManager(NULL) , m_pRcvManager(NULL) //, m_dwClientGaeaID(GAEAID_NULL)` → [`CNetUser`](../../symbols/33.md#sym-336cacd4fdac0a51d94b57eabb0193228a4bb576)
- [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L35-L39) `CNetUser::~CNetUser()` → [`~CNetUser`](../../symbols/3c.md#sym-3ce44823d5bea00a2b5541bccfffaed20bb248c6)
- [L41–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L41-L90) `int CNetUser::SetAcceptedClient( SOCKET s )` → [`SetAcceptedClient`](../../symbols/53.md#sym-53adb24a9f4fd89db5ecb64c542657aa8a6847b3)
- [L94–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L94-L108) `void CNetUser::CloseSocket()` → [`CloseSocket`](../../symbols/da.md#sym-da9338c0dd61294b29e0898ad92d0d2faaa486d4)
- [L210–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L210-L268) `int CNetUser::CloseClient()` → [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2)
- [L270–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L270-L377) `void CNetUser::Reset()` → [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223)
- [L379–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L379-L386) `void CNetUser::GspSetUUID( const TCHAR* szUUID )` → [`GspSetUUID`](../../symbols/f9.md#sym-f94c9622bb022c5429cf21c82e14c3964814af9e)
- [L388–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L388-L391) `TCHAR* CNetUser::GspGetUUID()` → [`GspGetUUID`](../../symbols/4d.md#sym-4d8787447d27b64bfd21f56c6c73f8aa677d01f2)
- [L393–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L393-L400) `void CNetUser::SetEncKey( const TCHAR* szEncKey )` → [`SetEncKey`](../../symbols/8b.md#sym-8bab9fc5d5d7158d3aedb01fecca287178c0af61)
- [L402–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L402-L405) `TCHAR* CNetUser::GetEncKey()` → [`GetEncKey`](../../symbols/7b.md#sym-7b579364e8a724eedd3e7a29fd8565ec29ae71f0)
- [L408–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L408-L415) `void CNetUser::KorSetUUID( const TCHAR* szUUID )` → [`KorSetUUID`](../../symbols/cc.md#sym-cc510bd107e51ddad5d4a35186f9cb0390367e88)
- [L417–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L417-L420) `TCHAR* CNetUser::KorGetUUID()` → [`KorGetUUID`](../../symbols/7a.md#sym-7ad047d2fb181c2b4174ca6cdd1e178ca865fef6)
- [L423–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L423-L430) `void CNetUser::JPSetUUID( const TCHAR* szUUID )` → [`JPSetUUID`](../../symbols/99.md#sym-999ee86086c779cafea962f42e785c30cbceb650)
- [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L432-L435) `TCHAR* CNetUser::JPGetUUID()` → [`JPGetUUID`](../../symbols/e6.md#sym-e6d741d4fe9a4c1ab24778929666e000ac9069e0)
- [L437–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L437-L444) `void CNetUser::TerraSetDecodedTID( const TCHAR* szDecodedTID )` → [`TerraSetDecodedTID`](../../symbols/60.md#sym-60c81a898d70246123ca03a718d3967d5df0dec6)
- [L446–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L446-L449) `TCHAR* CNetUser::TerraGetDecodedTID()` → [`TerraGetDecodedTID`](../../symbols/5c.md#sym-5c2ccf72398d25ce13ffe6130235dc57f1d92d07)
- [L451–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L451-L454) `void CNetUser::ResetUserID()` → [`ResetUserID`](../../symbols/0b.md#sym-0b5895091eb09f4178e374325f0f67173837702a)
- [L457–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L457-L460) `void CNetUser::ResetRcvBuffer()` → [`ResetRcvBuffer`](../../symbols/0a.md#sym-0a2213b2080a9b34203735b7548db1a142599584)
- [L463–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L463-L500) `int CNetUser::addRcvMsg(void* pMsg, DWORD dwSize)` → [`addRcvMsg`](../../symbols/71.md#sym-71b75baeb165d41475713cab379f69ad763ca9f8)
- [L503–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L503-L530) `void CNetUser::CheckGarbageMsg(void *msg)` → [`CheckGarbageMsg`](../../symbols/70.md#sym-70fb949cfe8c5774de6a90c50ef8deee1c59b309)
- [L533–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L533-L570) `void* CNetUser::getRcvMsg( bool bClient )` → [`getRcvMsg`](../../symbols/93.md#sym-930d8bcfd0e91d0ffbd86cbb4a2ee236b348b26d)
- [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L587-L590) `void CNetUser::SetSocket(SOCKET s)` → [`SetSocket`](../../symbols/61.md#sym-61b63f6d8402c83a57eeab2db4e10a419f588c66)
- [L592–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L592-L597) `void CNetUser::SetCryptKey(CRYPT_KEY ck)` → [`SetCryptKey`](../../symbols/0b.md#sym-0b4c9bacfa198c5393f876199969fe2e92c08173)
- [L599–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L599-L602) `CRYPT_KEY CNetUser::GetCryptKey()` → [`GetCryptKey`](../../symbols/b6.md#sym-b604a1ca896a6827a01c2913a0d8ed4dfeb977f3)
- [L604–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L604-L607) `SOCKET CNetUser::GetSOCKET()` → [`GetSOCKET`](../../symbols/7d.md#sym-7d2bdc29187eaef8938b1b8f0aae8549d6c1e2eb)
- [L609–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L609-L613) `void CNetUser::SetIP( TCHAR* szIP )` → [`SetIP`](../../symbols/d8.md#sym-d8c95e96d4814e27e1e55b0916a20c07df1ded81)
- [L615–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L615-L618) `TCHAR* CNetUser::GetIP()` → [`GetIP`](../../symbols/ca.md#sym-ca275a9e32b2fd614039a4b1928e55e4819a8f56)
- [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L620-L623) `void CNetUser::SetPort(USHORT usPort)` → [`SetPort`](../../symbols/c9.md#sym-c9335c05fbd2cf78f5ccf7b825fa529c40068886)
- [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L625-L628) `USHORT CNetUser::GetPort()` → [`GetPort`](../../symbols/33.md#sym-3348d16eeabe871df721df0f3b2cdc7cc79893cb)
- [L630–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L630-L633) `TCHAR* CNetUser::GspGetUserID()` → [`GspGetUserID`](../../symbols/c7.md#sym-c7ce5a4704848c8684455ef7b471f28e8615da9a)
- [L635–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L635-L639) `void CNetUser::GspSetUserID( const TCHAR* szGspUserID )` → [`GspSetUserID`](../../symbols/94.md#sym-94fda459d3e0211a16a093bb30f61e690776062f)
- [L641–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L641-L645) `void CNetUser::SetUserID( const TCHAR* szUserID )` → [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926)
- [L647–650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L647-L650) `TCHAR* CNetUser::GetUserID()` → [`GetUserID`](../../symbols/2f.md#sym-2fbc44262dcb31ee38ec147b4132b8977fb71c7b)
- [L652–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L652-L655) `void CNetUser::SetUserNum(int nUserNum)` → [`SetUserNum`](../../symbols/f0.md#sym-f06728d043366cf4899073df8ff8e44a623e717e)
- [L657–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L657-L660) `int CNetUser::GetUserNum()` → [`GetUserNum`](../../symbols/aa.md#sym-aa039c4716176987c555fed0453f86dd42528c6f)
- [L662–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L662-L665) `void CNetUser::SetLoginTime()` → [`SetLoginTime`](../../symbols/67.md#sym-671c0e88865098ec5e3af38691b7b5fbf9187a4a)
- [L667–670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L667-L670) `void CNetUser::SetNetMode(int nMode)` → [`SetNetMode`](../../symbols/0d.md#sym-0d39a51b52daa6560383b3acb73b26eeca952a10)
- [L672–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L672-L675) `int CNetUser::GetNetMode()` → [`GetNetMode`](../../symbols/cb.md#sym-cbf391e380d35250ec2b34555f84357d31342fac)
- [L677–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L677-L680) `void CNetUser::SetGaeaID(DWORD dwGaeaID)` → [`SetGaeaID`](../../symbols/43.md#sym-43bca1a4004c0b6930ae16f925bde6670fa5a450)
- [L682–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L682-L685) `DWORD CNetUser::GetGaeaID()` → [`GetGaeaID`](../../symbols/db.md#sym-dbd60313d02a743bf7156599e5688ad42a4ecdf4)
- [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L689-L692) `void CNetUser::SetChaNum(int nChaNum)` → [`SetChaNum`](../../symbols/f2.md#sym-f2970be315bc6d3007a397ee672b6c7106717fd9)
- [L694–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L694-L697) `int CNetUser::GetChaNum()` → [`GetChaNum`](../../symbols/be.md#sym-be23cfe1d5fc23ee58de371d26fb72ea727d1610)
- [L699–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L699-L702) `CTime CNetUser::GetLoginTime()` → [`GetLoginTime`](../../symbols/fd.md#sym-fdf7d41b65f67b10a1001c92adc3dc4b7605e857)
- [L746–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L746-L749) `void CNetUser::SetSlotAgentClient(DWORD dwSlot) // Agent 서버에서의 Client 와의 통신 슬롯` → [`SetSlotAgentClient`](../../symbols/9b.md#sym-9bafcfbaf242b30fe166bca9eb00de6bd3a58f4e)
- [L750–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L750-L753) `void CNetUser::SetSlotAgentField (DWORD dwSlot) // Agent 서버에서의 Field 서버와의 통신 슬롯` → [`SetSlotAgentField`](../../symbols/67.md#sym-671bcb150dc0b572c820ac06e2adf23fd00d5171)
- [L756–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L756-L759) `void CNetUser::SetSlotFieldAgent( DWORD dwSlot )` → [`SetSlotFieldAgent`](../../symbols/16.md#sym-162ad88743cc2ff75fb111fdc1ca25f596957d31)
- [L761–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L761-L764) `void CNetUser::SetSlotFieldClient(DWORD dwSlot) // Field 서버에서의 Client 와의 통신 슬롯` → [`SetSlotFieldClient`](../../symbols/0f.md#sym-0ffe0d22f29701906da4dd4fee7ce2e887af94a2)
- [L766–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L766-L769) `DWORD CNetUser::GetSlotAgentClient() // Agent 서버에서의 Client 와의 통신 슬롯` → [`GetSlotAgentClient`](../../symbols/ee.md#sym-ee93007486965e932de1ee422f3fe910c2088b57)
- [L771–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L771-L774) `DWORD CNetUser::GetSlotAgentField () // Agent 서버에서의 Field 서버와의 통신 슬롯` → [`GetSlotAgentField`](../../symbols/b1.md#sym-b167a4e40c7f8381b289cd5a2f7afa1c1673e698)
- [L776–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L776-L779) `DWORD CNetUser::GetSlotFieldAgent () // Field 서버에서의 Agent 서버와의 통신 슬롯` → [`GetSlotFieldAgent`](../../symbols/87.md#sym-87b30d1b3c48ae0f21ec27da96ef9209c4d9cc58)
- [L781–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L781-L784) `DWORD CNetUser::GetSlotFieldClient() // Field 서버에서의 Client 와의 통신 슬롯` → [`GetSlotFieldClient`](../../symbols/13.md#sym-13f81fe4b1cada9e3b164bd948e58d9038fda4e3)
- [L786–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L786-L789) `void CNetUser::SetSlotType( DWORD dwType )` → [`SetSlotType`](../../symbols/f9.md#sym-f952ade7357a32f6f6b8b9ebf4faf3d2cd381c5e)
- [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L791-L794) `DWORD CNetUser::GetSlotType()` → [`GetSlotType`](../../symbols/23.md#sym-23e63c821467a6ddd54b643f35e12854282ab9d3)
- [L827–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L827-L830) `void CNetUser::SetUserType(int nType)` → [`SetUserType`](../../symbols/79.md#sym-796814ecbe954257c76fb88e21129d6e15cbe361)
- [L832–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L832-L835) `int CNetUser::GetUserType()` → [`GetUserType`](../../symbols/20.md#sym-201847a81519233e50b60b4a68802d4d5ff085e2)
- [L837–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L837-L840) `void CNetUser::SetChaRemain( WORD wNum )` → [`SetChaRemain`](../../symbols/2f.md#sym-2f14e6705a2706c51b8e3d8865d5e453b19799e3)
- [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L842-L845) `void CNetUser::SetChaTestRemain(WORD wNum)` → [`SetChaTestRemain`](../../symbols/78.md#sym-786c7b5e6dda5f4e550bf2add50f80f885d78c10)
- [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L847-L850) `WORD CNetUser::GetChaRemain()` → [`GetChaRemain`](../../symbols/73.md#sym-73a04daa9ba75d03f5238445a2195f25fe5d5fc6)
- [L852–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L852-L855) `WORD CNetUser::GetChaTestRemain()` → [`GetChaTestRemain`](../../symbols/b4.md#sym-b43841eaa6b285ac34c15826a2ac9a151ad395e7)
- [L857–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L857-L860) `__time64_t CNetUser::GetPremiumDate()` → [`GetPremiumDate`](../../symbols/88.md#sym-88820c98eaf1a691e400212135e0b4c91c562cf2)
- [L862–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L862-L865) `void CNetUser::SetPremiumDate(__time64_t tTime)` → [`SetPremiumDate`](../../symbols/08.md#sym-086381124afde22ed983620e47a34c091c48fa16)
- [L867–870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L867-L870) `void CNetUser::SetChinaGameTime( int nChinaGameTime )` → [`SetChinaGameTime`](../../symbols/01.md#sym-01a6fb8dec94f65a7ff2a8c37216fe403364e8d2)
- [L872–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L872-L875) `void CNetUser::SetChinaOfflineTime( int nChinaOfflineTime )` → [`SetChinaOfflineTime`](../../symbols/70.md#sym-70549997a7128221757fd6f834b90b248b68fb02)
- [L877–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L877-L880) `void CNetUser::SetLastLoginDate( __time64_t tTime )` → [`SetLastLoginDate`](../../symbols/ba.md#sym-ba205bf4dfbde7b64ad469c0fcc524b9998eb36c)
- [L882–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L882-L885) `void CNetUser::SetVTGameTime( int nVTGameTime )` → [`SetVTGameTime`](../../symbols/04.md#sym-04a64c21a2a57bf92b06f12f6f790efecebca89d)
- [L888–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L888-L891) `int CNetUser::GetVTGameTime()` → [`GetVTGameTime`](../../symbols/05.md#sym-05a7c58a0c14f2ac0584d0c7629b1aeb98dde73f)
- [L893–896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L893-L896) `int CNetUser::GetChinaGameTime()` → [`GetChinaGameTime`](../../symbols/dd.md#sym-dd137673049e4c5185dfb0840e4746f59e814b91)
- [L898–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L898-L901) `int CNetUser::GetChinaOfflineTime()` → [`GetChinaOfflineTime`](../../symbols/37.md#sym-37605a2563a078334580f9079565f26a24dc61f4)
- [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L903-L906) `__time64_t CNetUser::GetLastLoginDate()` → [`GetLastLoginDate`](../../symbols/99.md#sym-99976a073fc2d1742b5584d70e4c4f64ea1fcabb)
- [L908–911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L908-L911) `void CNetUser::SetChinaUserAge( int nChinaUserAge )` → [`SetChinaUserAge`](../../symbols/51.md#sym-51b62edbcd56c74153fd30121e007439081b05f0)
- [L913–916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L913-L916) `int CNetUser::GetChinaUserAge()` → [`GetChinaUserAge`](../../symbols/f7.md#sym-f7487040a1824800a4618415d4b2d92c3fb4ea01)
- [L918–921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L918-L921) `__time64_t CNetUser::GetChatBlockDate()` → [`GetChatBlockDate`](../../symbols/24.md#sym-24486fa3fe43ea56cbc37341f5720be39a92dc1f)
- [L923–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L923-L926) `void CNetUser::SetChatBlockDate(__time64_t tTime)` → [`SetChatBlockDate`](../../symbols/8a.md#sym-8a97df9c70cfbe44bd6b26e6279a149b8f2b78d8)
- [L928–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L928-L941) `void CNetUser::SetChannel(int nChannel)` → [`SetChannel`](../../symbols/5d.md#sym-5d460d6641fd3e53a8bb834e5f4d31a26dff0bea)
- [L943–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L943-L946) `int CNetUser::GetChannel()` → [`GetChannel`](../../symbols/9c.md#sym-9c4fab34e14762e3a359b7f2e8e07ccc9d4bccba)
- [L948–951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L948-L951) `bool CNetUser::IsAccountPass()` → [`IsAccountPass`](../../symbols/11.md#sym-1170544aa92547da3a34d868643a453f64e0929b)
- [L953–956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L953-L956) `void CNetUser::SetAccountPass(bool bPASS)` → [`SetAccountPass`](../../symbols/41.md#sym-414c74dd407020a300d72b8d747697f6512bf57a)
- [L959–962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L959-L962) `bool CNetUser::IsAccountPassing()` → [`IsAccountPassing`](../../symbols/ef.md#sym-efc7c0a93c87f283507c1a038f8086ae8f184659)
- [L965–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L965-L968) `void CNetUser::SetAccountPassing(bool bPassing)` → [`SetAccountPassing`](../../symbols/bf.md#sym-bf1c9cbd60ee149c5d639af726bcf1d9a3b93f47)
- [L970–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L970-L973) `WORD CNetUser::ThaiGetFlag ()` → [`ThaiGetFlag`](../../symbols/99.md#sym-999ede4bc45fe076e365330bde1219e2ae972731)
- [L975–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L975-L978) `void CNetUser::ThaiSetFlag (WORD wFlag)` → [`ThaiSetFlag`](../../symbols/a3.md#sym-a31a3b6beb1895afea08680830d65a1276593c0c)
- [L980–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L980-L983) `void CNetUser::ThaiSetTodayPlayTime (WORD wMinutes)` → [`ThaiSetTodayPlayTime`](../../symbols/09.md#sym-0990407340af69f4b822e3f9ca3d1e6388f5de6a)
- [L985–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L985-L1001) `bool CNetUser::ThaiIs3HourOver (CTime& currentTime)` → [`ThaiIs3HourOver`](../../symbols/52.md#sym-52759e7aa582cc7e6f1ed72590a6f58b90a8a009)
- [L1004–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1004-L1007) `int CNetUser::addSendMsg( void* pMsg, DWORD dwSize )` → [`addSendMsg`](../../symbols/10.md#sym-100e65fcb7dd75dc2e9754b6ea4cdd019e4dc725)
- [L1010–1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1010-L1013) `void* CNetUser::getSendBuffer()` → [`getSendBuffer`](../../symbols/58.md#sym-58da1040c05687fdb0b1bb81566cd468bc41f0d6)
- [L1016–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1016-L1019) `int CNetUser::getSendSize()` → [`getSendSize`](../../symbols/1e.md#sym-1e11d0bef3a0fd805e820b3b9beed88f5e2354d5)
- [L1066–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1066-L1069) `void CNetUser::IncLoginAttempt()` → [`IncLoginAttempt`](../../symbols/d9.md#sym-d9c522050b3a99be7c80d4dd25a750142bf0ed75)
- [L1072–1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1072-L1075) `WORD CNetUser::GetLoginAttempt()` → [`GetLoginAttempt`](../../symbols/82.md#sym-82439f04eff4e4b09565889c53a3a6724549415e)
- [L1077–1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1077-L1087) `void CNetUser::SetRandomPassNumber(int nNumber)` → [`SetRandomPassNumber`](../../symbols/60.md#sym-60b2b926a0059d8b0ad7e4594384a634ffd9f042)
- [L1089–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1089-L1092) `int CNetUser::GetRandomPassNumber()` → [`GetRandomPassNumber`](../../symbols/b0.md#sym-b0f4bebeb8aaefd07bb965d1b12fcbb3afe292b4)
- [L1095–1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1095-L1098) `void CNetUser::SetExtremeCreateM( int nExtremeM )` → [`SetExtremeCreateM`](../../symbols/99.md#sym-9930c04583b9ce760b65b47e5d442927801957d8)
- [L1101–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1101-L1104) `void CNetUser::SetExtremeCreateW( int nExtremeW )` → [`SetExtremeCreateW`](../../symbols/0e.md#sym-0e328de2955ee40536c302acd89f853ddd4c6379)
- [L1107–1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1107-L1110) `void CNetUser::SetExtremeCheckM( int nExtremeCheckM )` → [`SetExtremeCheckM`](../../symbols/fa.md#sym-fa45a0785aeb4162ea70d5545f556a5990c9b5bf)
- [L1113–1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1113-L1116) `void CNetUser::SetExtremeCheckW( int nExtremeCheckW )` → [`SetExtremeCheckW`](../../symbols/2a.md#sym-2a8152f0e2fbe1db374784b2f0053cd656e6ced4)
- [L1119–1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1119-L1122) `int CNetUser::GetExtremeM()` → [`GetExtremeM`](../../symbols/df.md#sym-df424daa14cf81e3079c96acf5a0fadd1add6761)
- [L1125–1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1125-L1128) `int CNetUser::GetExtremeW()` → [`GetExtremeW`](../../symbols/f9.md#sym-f9bbcbf7dbfeb6fadfcc53cab830ee3590b6aa52)
- [L1133–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1133-L1136) `int CNetUser::GetExtremeCheckM()` → [`GetExtremeCheckM`](../../symbols/fe.md#sym-fea6572897fecd0779f153cc6ea5240e85aba831)
- [L1138–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1138-L1141) `int CNetUser::GetExtremeCheckW()` → [`GetExtremeCheckW`](../../symbols/8b.md#sym-8b73d89b9d58bf2d38ae03cc285abb90bf1d674a)
- [L1144–1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1144-L1147) `void CNetUser::SetExtremeCreateDBM( int nExtremeDBM )` → [`SetExtremeCreateDBM`](../../symbols/b6.md#sym-b6e54b4ff54135862a7162224e778cd281cd124f)
- [L1150–1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1150-L1153) `void CNetUser::SetExtremeCreateDBW( int nExtremeDBW )` → [`SetExtremeCreateDBW`](../../symbols/94.md#sym-94d6830fe778c97072fb1fe0dee05d8e9d5fdd8f)
- [L1156–1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1156-L1159) `int CNetUser::GetExtremeDBM()` → [`GetExtremeDBM`](../../symbols/72.md#sym-72e74b07726c40b34de150ed3653f55e079843f2)
- [L1162–1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1162-L1165) `int CNetUser::GetExtremeDBW()` → [`GetExtremeDBW`](../../symbols/02.md#sym-020cf6e88d14ab91a1673cd9d63e3fc7947c80b1)
- [L1182–1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1182-L1185) `void CNetUser::SetThaiClass( int nThaiCC_Class )` → [`SetThaiClass`](../../symbols/51.md#sym-51dac901b7f38b27460b517e012df965758548b1)
- [L1188–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1188-L1191) `int CNetUser::GetThaiClass()` → [`GetThaiClass`](../../symbols/b8.md#sym-b8e3ddf91468de6ae87ca5a9e81e0847d9201dfe)
- [L1195–1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1195-L1198) `void CNetUser::SetMyClass( int nMyCC_Class )` → [`SetMyClass`](../../symbols/f8.md#sym-f89b9ff13ca281e13eed028565d982f43280c088)
- [L1201–1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1201-L1204) `int CNetUser::GetMyClass()` → [`GetMyClass`](../../symbols/3b.md#sym-3bb683a86ace643605479047f935cd85f110edab)
- [L1261–1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1261-L1264) `bool CNetUser::IsRegister()` → [`IsRegister`](../../symbols/0e.md#sym-0e13adc0bbfb77478c432e7b334f4b774fb35868)
- [L1267–1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1267-L1270) `bool CNetUser::IsRegisterWait()` → [`IsRegisterWait`](../../symbols/51.md#sym-5141a230a891bf9769ac07b5a92b7279684e7213)
- [L1273–1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1273-L1276) `void CNetUser::SetRegister( bool bSet )` → [`SetRegister`](../../symbols/51.md#sym-5196904c01b2acc2c85148d344be5f2b79ae50c6)
- [L1279–1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1279-L1282) `void CNetUser::SetRegisterWait( bool bSet )` → [`SetRegisterWait`](../../symbols/fe.md#sym-fe8186588ac8d05faadd3c1eb10705cc2fa65e11)


### CNetUser::CNetUser — [L25–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L25-L33)

`CNetUser::CNetUser() : m_pSendManager(NULL) , m_pRcvManager(NULL) //, m_dwClientGaeaID(GAEAID_NULL)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L30) **assignment_expression** `m_pSendManager = new CSendMsgBuffer()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L30) **new_expression** `new CSendMsgBuffer()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L31) **assignment_expression** `m_pRcvManager = new CRcvMsgBuffer()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L31) **new_expression** `new CRcvMsgBuffer()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L32) **call_expression** `Reset()`


### CNetUser::~CNetUser — [L35–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L35-L39)

`CNetUser::~CNetUser()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L37) **call_expression** `SAFE_DELETE(m_pSendManager)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L38) **call_expression** `SAFE_DELETE(m_pRcvManager)`


### CNetUser::SetAcceptedClient — [L41–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L41-L90)

`int CNetUser::SetAcceptedClient( SOCKET s )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L44) **call_expression** `LockOn()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L46) **binary_expression** `s == INVALID_SOCKET`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L46) **if_statement** `if (s == INVALID_SOCKET)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L48) **call_expression** `LockOff()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L49) **return_statement** `return NET_ERROR;`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L53) **binary_expression** `m_Socket != INVALID_SOCKET`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L53) **if_statement** `if (m_Socket != INVALID_SOCKET)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55) **call_expression** `CConsoleMessage::GetInstance()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>") )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55) **call_expression** `_T("<string>")`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L59) **call_expression** `::closesocket(m_Socket)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L59) **init_declarator** `nRetCode = ::closesocket(m_Socket)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L60) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L60) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L62) **assignment_expression** `nRetCode = ::WSAGetLastError()`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L62) **call_expression** `::WSAGetLastError()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L63) **call_expression** `CConsoleMessage::GetInstance()`
- [L63–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L63-L65) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nRetCode)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L64) **call_expression** `_T("<string>")`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L69) **init_declarator** `nSize = 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L72) **call_expression** `::SecureZeroMemory(&sAddrIn, sizeof(sockaddr_in))`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L72) **sizeof_expression** `sizeof(sockaddr_in)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L73) **assignment_expression** `m_Socket = s`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L74) **assignment_expression** `nSize = sizeof(sockaddr_in)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L74) **sizeof_expression** `sizeof(sockaddr_in)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L77) **call_expression** `::getpeername(m_Socket, (sockaddr *) &sAddrIn, &nSize)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L77) **cast_expression** `(sockaddr *) &sAddrIn`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L78) **binary_expression** `MAX_IP_LENGTH+1`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L78) **call_expression** `::StringCchCopy(m_szIp, MAX_IP_LENGTH+1, ::inet_ntoa(sAddrIn.sin_addr))`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L78) **call_expression** `::inet_ntoa(sAddrIn.sin_addr)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L79) **assignment_expression** `m_usPort = ::ntohs( sAddrIn.sin_port )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L79) **call_expression** `::ntohs( sAddrIn.sin_port )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L80) **assignment_expression** `m_dwLastMsgTime = timeGetTime()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L80) **call_expression** `timeGetTime()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L81) **assignment_expression** `m_dwLastSaveTime = m_dwLastMsgTime`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L82) **assignment_expression** `m_emOnline = NET_ONLINE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L83) **assignment_expression** `m_bHeartBeat = true`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L85) **call_expression** `m_csa.Init()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L87) **call_expression** `LockOff()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L88) **return_statement** `return NET_OK;`


### CNetUser::CloseSocket — [L94–108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L94-L108)

`void CNetUser::CloseSocket()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L96) **binary_expression** `m_Socket != INVALID_SOCKET`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L96) **if_statement** `if (m_Socket != INVALID_SOCKET)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L98) **call_expression** `::shutdown( m_Socket, SD_BOTH )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L99) **call_expression** `::closesocket(m_Socket)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L99) **init_declarator** `nRetCode = ::closesocket(m_Socket)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L100) **assignment_expression** `m_Socket = INVALID_SOCKET`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L102) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L102) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L104) **assignment_expression** `nRetCode = ::WSAGetLastError()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L104) **call_expression** `::WSAGetLastError()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105) **call_expression** `CConsoleMessage::GetInstance()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nRetCode)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105) **call_expression** `_T("<string>")`


### CNetUser::CloseClient — [L210–268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L210-L268)

`int CNetUser::CloseClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L212) **init_declarator** `nRetCode = 0`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L213) **call_expression** `LockOn()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L215) **binary_expression** `m_emOnline == NET_ONLINE`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L215) **if_statement** `if (m_emOnline == NET_ONLINE)`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L217) **call_expression** `m_csa.Close()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L219) **assignment_expression** `nRetCode = ::closesocket(m_Socket)`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L219) **call_expression** `::closesocket(m_Socket)`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L220) **binary_expression** `nRetCode == SOCKET_ERROR`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L220) **if_statement** `if (nRetCode == SOCKET_ERROR)`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L222) **assignment_expression** `nRetCode = ::WSAGetLastError()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L222) **call_expression** `::WSAGetLastError()`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L223) **binary_expression** `nRetCode == WSANOTINITIALISED`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L223) **if_statement** `if (nRetCode == WSANOTINITIALISED) // A successful WSAStartup call must occur before using this function.`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L225) **call_expression** `CConsoleMessage::GetInstance()`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L225) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L227) **binary_expression** `nRetCode == WSAENETDOWN`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L227) **if_statement** `if (nRetCode == WSAENETDOWN) // The network subsystem has failed.`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L229) **call_expression** `CConsoleMessage::GetInstance()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L229) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L231) **binary_expression** `nRetCode == WSAENOTSOCK`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L231) **if_statement** `if (nRetCode == WSAENOTSOCK) // The descriptor is not a socket.`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L233) **call_expression** `CConsoleMessage::GetInstance()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L233) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L235) **binary_expression** `nRetCode == WSAEINPROGRESS`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L235) **if_statement** `if (nRetCode == WSAEINPROGRESS) // A blocking Windows Sockets 1.1 call is in progress, or the service provider is still processing a callback function.`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L237) **call_expression** `CConsoleMessage::GetInstance()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L237) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L239) **binary_expression** `nRetCode == WSAEINTR`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L239) **if_statement** `if (nRetCode == WSAEINTR) // The (blocking) Windows Socket 1.1 call was canceled through WSACancelBlockingCall.`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L241) **call_expression** `CConsoleMessage::GetInstance()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L241) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L243) **binary_expression** `nRetCode == WSAEWOULDBLOCK`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L243) **if_statement** `if (nRetCode == WSAEWOULDBLOCK) // The socket is marked as nonblocking and SO_LINGER is set to a nonzero time-out value.`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L245) **call_expression** `CConsoleMessage::GetInstance()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L245) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L249) **call_expression** `CConsoleMessage::GetInstance()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L249) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", nRetCode)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L252) **call_expression** `Reset()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L253) **call_expression** `LockOff()`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L254) **return_statement** `return NET_OK;`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L258) **binary_expression** `nCloseClientError < 100`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L258) **if_statement** `if (nCloseClientError < 100)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L260) **call_expression** `CConsoleMessage::GetInstance()`
- [L260–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L260-L262) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"), nCloseClientError )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L261) **call_expression** `_T("<string>")`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L263) **update_expression** `nCloseClientError++`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L265) **call_expression** `LockOff()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L266) **return_statement** `return NET_ERROR;`


### CNetUser::Reset — [L270–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L270-L377)

`void CNetUser::Reset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L275) **assignment_expression** `m_Socket = INVALID_SOCKET`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L276) **assignment_expression** `m_nNetMode = NET_PACKET_HEAD`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L277) **assignment_expression** `m_emOnline = NET_OFFLINE`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L278) **assignment_expression** `m_usPort = 0`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L279) **assignment_expression** `m_dwLastMsgTime = 0`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L280) **assignment_expression** `m_dwLastSaveTime = 0`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L281) **assignment_expression** `m_nPing = 0`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L282) **assignment_expression** `m_wChaRemain = 0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L283) **assignment_expression** `m_wChaTestRemain = 0`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L285) **assignment_expression** `m_nChaNum = 0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L286) **assignment_expression** `m_nUserType = 0`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L287) **assignment_expression** `m_dwGaeaID = GAEAID_NULL`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L288) **assignment_expression** `m_dwSlotAgentClient = 0`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L289) **assignment_expression** `m_dwSlotAgentField = 0`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L290) **assignment_expression** `m_dwSlotFieldAgent = 0`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L291) **assignment_expression** `m_dwSlotFieldClient = 0`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L292) **assignment_expression** `m_dwSlotType = 0`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L294) **assignment_expression** `m_uib.nKey = 0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L295) **assignment_expression** `m_uib.nKeyDirection = 0`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L296) **assignment_expression** `m_uib.nUserNum = -1`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L297) **assignment_expression** `m_bACCOUNT_PASS = false`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L298) **assignment_expression** `m_bACCOUNT_PASSING = false`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L300) **assignment_expression** `m_ck.nKey = 0`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L301) **assignment_expression** `m_ck.nKeyDirection = 0`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L303) **assignment_expression** `m_bHeartBeat = false`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L304) **assignment_expression** `m_nChannel = -1`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L305) **assignment_expression** `m_wInvalidPacketCount = 0`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L307) **init_declarator** `cTemp(1970, 2, 1, 0, 0, 0)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L308) **assignment_expression** `m_tPremiumDate = cTemp.GetTime()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L308) **call_expression** `cTemp.GetTime()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L310) **init_declarator** `cTemp2(1970, 2, 1, 0, 0, 0)`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L311) **assignment_expression** `m_tChatBlockDate = cTemp2.GetTime()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L311) **call_expression** `cTemp2.GetTime()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L313) **assignment_expression** `m_nRandomPass = 0`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L318) **binary_expression** `USR_ID_LENGTH+1`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L318) **binary_expression** `sizeof(TCHAR) * (USR_ID_LENGTH+1)`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L318) **call_expression** `memset( m_uib.szUserID, 0, sizeof(TCHAR) * (USR_ID_LENGTH+1) )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L318) **sizeof_expression** `sizeof(TCHAR)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L319) **binary_expression** `MAX_IP_LENGTH+1`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L319) **binary_expression** `sizeof(TCHAR) * (MAX_IP_LENGTH+1)`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L319) **call_expression** `memset( m_szIp, 0, sizeof(TCHAR) * (MAX_IP_LENGTH+1) )`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L319) **sizeof_expression** `sizeof(TCHAR)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L320) **binary_expression** `TERRA_TID_DECODE+1`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L320) **binary_expression** `sizeof(TCHAR) * (TERRA_TID_DECODE+1)`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L320) **call_expression** `memset( m_szDecodedTID, 0, sizeof(TCHAR) * (TERRA_TID_DECODE+1) )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L320) **sizeof_expression** `sizeof(TCHAR)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L321) **binary_expression** `sizeof(TCHAR) * (UUID_STR_LENGTH)`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L321) **call_expression** `memset( m_szUUID, 0, sizeof(TCHAR) * (UUID_STR_LENGTH) )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L321) **sizeof_expression** `sizeof(TCHAR)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L322) **binary_expression** `ENCRYPT_KEY+1`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L322) **binary_expression** `sizeof(TCHAR) * (ENCRYPT_KEY+1)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L322) **call_expression** `memset( m_szEncryptKeyHeart, 0, sizeof(TCHAR) * (ENCRYPT_KEY+1) )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L322) **sizeof_expression** `sizeof(TCHAR)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L327) **call_expression** `m_pSendManager->reset()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L328) **call_expression** `m_pRcvManager->reset()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L330) **assignment_expression** `m_wLoginAttempt = 0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L332) **assignment_expression** `m_nMyCC_Class = 0`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L336) **assignment_expression** `m_wThaiFlag = 0`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L337) **assignment_expression** `m_wThaiTodayGamePlayTime = 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L338) **assignment_expression** `m_nThaiCC_Class = 0`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L341) **assignment_expression** `m_bNProtectAuth = true`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L342) **assignment_expression** `m_bNProtectFirstCheck = true`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L343) **assignment_expression** `m_bNProtectFirstAuthPass = false`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L347) **assignment_expression** `m_nExtremeM = 0`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L348) **assignment_expression** `m_nExtremeW = 0`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L349) **assignment_expression** `m_nExtremeCheckM = 0`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L350) **assignment_expression** `m_nExtremeCheckW = 0`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L352) **assignment_expression** `m_nExtremeDBM = 0`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L353) **assignment_expression** `m_nExtremeDBW = 0`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L356) **assignment_expression** `m_nChinaGameTime = 0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L357) **assignment_expression** `m_nChinaOfflineTime = 0`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L358) **init_declarator** `cTemp3(1970, 2, 1, 0, 0, 0)`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L359) **assignment_expression** `m_tLastLoginTime = cTemp3.GetTime()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L359) **call_expression** `cTemp3.GetTime()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L362) **assignment_expression** `m_nVTGameTime = 0`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L364) **assignment_expression** `m_nChinaUserAge = 0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L366) **assignment_expression** `m_wConSendError = 0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L368) **call_expression** `ZeroMemory( m_szRecvGarbageMsg[0], 12 )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L369) **call_expression** `ZeroMemory( m_szRecvGarbageMsg[1], 12 )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L372) **assignment_expression** `m_dwGarbageNum = 0`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L375) **assignment_expression** `m_bREGISTER = FALSE`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L376) **assignment_expression** `m_bREGISTERWAIT = FALSE`


### CNetUser::GspSetUUID — [L379–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L379-L386)

`void CNetUser::GspSetUUID( const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L381) **binary_expression** `szUUID == NULL`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L381) **if_statement** `if (szUUID == NULL)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L382) **return_statement** `return;`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L384) **call_expression** `StringCchCopy( m_szUUID, UUID_STR_LENGTH, szUUID )`


### CNetUser::GspGetUUID — [L388–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L388-L391)

`TCHAR* CNetUser::GspGetUUID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L390) **return_statement** `return m_szUUID;`


### CNetUser::SetEncKey — [L393–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L393-L400)

`void CNetUser::SetEncKey( const TCHAR* szEncKey )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L395) **binary_expression** `szEncKey == NULL`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L395) **if_statement** `if (szEncKey == NULL)`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L396) **return_statement** `return;`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L398) **binary_expression** `ENCRYPT_KEY+1`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L398) **call_expression** `StringCchCopy( m_szEncryptKeyHeart, ENCRYPT_KEY+1, szEncKey )`


### CNetUser::GetEncKey — [L402–405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L402-L405)

`TCHAR* CNetUser::GetEncKey()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L404) **return_statement** `return m_szEncryptKeyHeart;`


### CNetUser::KorSetUUID — [L408–415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L408-L415)

`void CNetUser::KorSetUUID( const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L410) **binary_expression** `szUUID == NULL`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L410) **if_statement** `if (szUUID == NULL)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L411) **return_statement** `return;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L413) **call_expression** `StringCchCopy( m_szUUID, UUID_STR_LENGTH, szUUID )`


### CNetUser::KorGetUUID — [L417–420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L417-L420)

`TCHAR* CNetUser::KorGetUUID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L419) **return_statement** `return m_szUUID;`


### CNetUser::JPSetUUID — [L423–430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L423-L430)

`void CNetUser::JPSetUUID( const TCHAR* szUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L425) **binary_expression** `szUUID == NULL`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L425) **if_statement** `if (szUUID == NULL)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L426) **return_statement** `return;`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L428) **call_expression** `StringCchCopy( m_szUUID, UUID_STR_LENGTH, szUUID )`


### CNetUser::JPGetUUID — [L432–435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L432-L435)

`TCHAR* CNetUser::JPGetUUID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L434) **return_statement** `return m_szUUID;`


### CNetUser::TerraSetDecodedTID — [L437–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L437-L444)

`void CNetUser::TerraSetDecodedTID( const TCHAR* szDecodedTID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L439) **binary_expression** `szDecodedTID == NULL`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L439) **if_statement** `if (szDecodedTID == NULL)`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L440) **return_statement** `return;`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L442) **binary_expression** `TERRA_TID_DECODE+1`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L442) **call_expression** `StringCchCopy( m_szDecodedTID, TERRA_TID_DECODE+1, szDecodedTID )`


### CNetUser::TerraGetDecodedTID — [L446–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L446-L449)

`TCHAR* CNetUser::TerraGetDecodedTID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L448) **return_statement** `return m_szDecodedTID;`


### CNetUser::ResetUserID — [L451–454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L451-L454)

`void CNetUser::ResetUserID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L453) **binary_expression** `sizeof(TCHAR) * USR_ID_LENGTH`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L453) **call_expression** `memset(m_uib.szUserID, 0, sizeof(TCHAR) * USR_ID_LENGTH)`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L453) **sizeof_expression** `sizeof(TCHAR)`


### CNetUser::ResetRcvBuffer — [L457–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L457-L460)

`void CNetUser::ResetRcvBuffer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L459) **call_expression** `m_pRcvManager->reset()`


### CNetUser::addRcvMsg — [L463–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L463-L500)

`int CNetUser::addRcvMsg(void* pMsg, DWORD dwSize)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L465) **call_expression** `ASSERT(pMsg)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L467) **binary_expression** `(pMsg == NULL) \|\| (dwSize > NET_DATA_BUFSIZE)`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L467) **binary_expression** `dwSize > NET_DATA_BUFSIZE`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L467) **binary_expression** `pMsg == NULL`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L467) **if_statement** `if ((pMsg == NULL) \|\| (dwSize > NET_DATA_BUFSIZE))`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L467) **return_statement** `return NET_ERROR;`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L469) **call_expression** `IsOnline()`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L469) **if_statement** `if (!IsOnline())`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L469) **unary_expression** `!IsOnline()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471) **call_expression** `CConsoleMessage::GetInstance()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"))`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471) **call_expression** `_T("<string>")`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L472) **call_expression** `Reset()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L474) **return_statement** `return NET_ERROR;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L478) **cast_expression** `(int) dwSize`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L478) **init_declarator** `nRcvSize = (int) dwSize`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L479) **binary_expression** `m_pRcvManager->getRcvSize()+nRcvSize`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L479) **call_expression** `m_pRcvManager->getRcvSize()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L479) **init_declarator** `nTotalRcvSize = m_pRcvManager->getRcvSize()+nRcvSize`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L481) **binary_expression** `nTotalRcvSize < 0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L481) **if_statement** `if (nTotalRcvSize < 0 )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483) **call_expression** `CConsoleMessage::GetInstance()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nTotalRcvSize, m_szIp)`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483) **call_expression** `_T("<string>")`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L484) **call_expression** `ResetRcvBuffer()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L485) **return_statement** `return NET_ERROR;`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L489) **binary_expression** `nTotalRcvSize > NET_DATA_CLIENT_MSG_BUFSIZE`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L489) **if_statement** `if (nTotalRcvSize > NET_DATA_CLIENT_MSG_BUFSIZE)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491) **call_expression** `CConsoleMessage::GetInstance()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491) **call_expression** `CConsoleMessage::GetInstance()->Write(_T("<string>"), nTotalRcvSize, m_szIp)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491) **call_expression** `_T("<string>")`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L492) **call_expression** `ResetRcvBuffer()`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L493) **return_statement** `return NET_ERROR;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L497) **call_expression** `m_pRcvManager->addRcvMsg(pMsg, nRcvSize)`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L498) **return_statement** `return NET_OK;`


### CNetUser::CheckGarbageMsg — [L503–530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L503-L530)

`void CNetUser::CheckGarbageMsg(void *msg)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L506) **call_expression** `m_pRcvManager->getGarbageMsg()`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L506) **call_expression** `strcpy( szTempChar, m_pRcvManager->getGarbageMsg() )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L508) **binary_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[0] ) != 0`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L508) **call_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[0] )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L508) **if_statement** `if( strcmp( szTempChar, m_szRecvGarbageMsg[0] ) != 0 && strcmp( szTempChar, m_szRecvGarbageMsg[1] ) != 0 && // strcmp( szTempChar, m_szRecvGarbageMsg[2] ) != 0 && strlen( szTempChar ) != 0 )`
- [L508–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L508-L509) **binary_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[0] ) != 0 && strcmp( szTempChar, m_szRecvGarbageMsg[1] ) != 0`
- [L508–511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L508-L511) **binary_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[0] ) != 0 && strcmp( szTempChar, m_szRecvGarbageMsg[1] ) != 0 && // strcmp( szTempChar, m_szRecvGarbageMsg[2] ) != 0 && strlen( szTempChar ) != 0`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L509) **binary_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[1] ) != 0`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L509) **call_expression** `strcmp( szTempChar, m_szRecvGarbageMsg[1] )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L511) **binary_expression** `strlen( szTempChar ) != 0`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L511) **call_expression** `strlen( szTempChar )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L513) **call_expression** `strcpy( m_szRecvGarbageMsg[m_dwGarbageNum], szTempChar )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L514) **update_expression** `m_dwGarbageNum++`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L515) **assignment_expression** `m_dwGarbageNum = 0`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L515) **binary_expression** `m_dwGarbageNum >= 2`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L515) **if_statement** `if( m_dwGarbageNum >= 2 )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L517) **cast_expression** `(NET_MSG_GENERIC*)msg`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L517) **init_declarator** `* pNmg = (NET_MSG_GENERIC*)msg`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L519) **init_declarator** `szTempChar2[128] = {0,}`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L520) **binary_expression** `pNmg->nType < NET_MSG_LOBBY`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L520) **call_expression** `sprintf( szTempChar2, "<string>", NET_MSG_LGIN, (DWORD)pNmg->nType )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L520) **cast_expression** `(DWORD)pNmg->nType`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L520) **if_statement** `if( pNmg->nType < NET_MSG_LOBBY )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L521) **binary_expression** `pNmg->nType < NET_MSG_GCTRL`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L521) **call_expression** `sprintf( szTempChar2, "<string>", NET_MSG_LOBBY, (DWORD)pNmg->nType )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L521) **cast_expression** `(DWORD)pNmg->nType`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L521) **if_statement** `if( pNmg->nType < NET_MSG_GCTRL )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L522) **call_expression** `sprintf( szTempChar2, "<string>", NET_MSG_GCTRL, (DWORD)pNmg->nType )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L522) **cast_expression** `(DWORD)pNmg->nType`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L524) **call_expression** `CConsoleMessage::GetInstance()`
- [L524–525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L524-L525) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", m_nChannel, m_szIp, m_uib.nUserNum, m_uib.szUserID, szTempChar, szTempChar2 )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L527) **call_expression** `CIPFilter::GetInstance()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L527) **call_expression** `CIPFilter::GetInstance()->AddIPBlock( m_szIp, true )`


### CNetUser::getRcvMsg — [L533–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L533-L570)

`void* CNetUser::getRcvMsg( bool bClient )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L535) **call_expression** `IsOnline()`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L535) **if_statement** `if (!IsOnline())`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L535) **unary_expression** `!IsOnline()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L537) **call_expression** `CConsoleMessage::GetInstance()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L537) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>")`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L538) **call_expression** `Reset()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L539) **return_statement** `return NULL;`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543) **binary_expression** `m_dwSlotType == NET_SLOT_AGENT`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543) **binary_expression** `m_dwSlotType == NET_SLOT_AGENT \|\| m_dwSlotType == NET_SLOT_FIELD`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543) **binary_expression** `m_dwSlotType == NET_SLOT_FIELD`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543) **if_statement** `if( m_dwSlotType == NET_SLOT_AGENT \|\| m_dwSlotType == NET_SLOT_FIELD \|\| m_dwSlotType == NET_SLOT_SESSION \|\| m_dwSlotType == NET_SLOT_FLDSVR )`
- [L543–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543-L544) **binary_expression** `m_dwSlotType == NET_SLOT_AGENT \|\| m_dwSlotType == NET_SLOT_FIELD \|\| m_dwSlotType == NET_SLOT_SESSION`
- [L543–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L543-L544) **binary_expression** `m_dwSlotType == NET_SLOT_AGENT \|\| m_dwSlotType == NET_SLOT_FIELD \|\| m_dwSlotType == NET_SLOT_SESSION \|\| m_dwSlotType == NET_SLOT_FLDSVR`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L544) **binary_expression** `m_dwSlotType == NET_SLOT_FLDSVR`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L544) **binary_expression** `m_dwSlotType == NET_SLOT_SESSION`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L545) **assignment_expression** `bClient = FALSE`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L548) **if_statement** `if( bClient )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L550) **call_expression** `m_pRcvManager->getMsg(bClient)`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L550) **init_declarator** `* msg = m_pRcvManager->getMsg(bClient)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L551) **binary_expression** `msg != NULL`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L551) **call_expression** `CheckGarbageMsg(msg)`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L551) **if_statement** `if( msg != NULL )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L552) **binary_expression** `strlen( m_pRcvManager->getGarbageMsg() ) == 0`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L552) **call_expression** `m_pRcvManager->getGarbageMsg()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L552) **call_expression** `strlen( m_pRcvManager->getGarbageMsg() )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L552) **if_statement** `if( strlen( m_pRcvManager->getGarbageMsg() ) == 0 )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L554) **call_expression** `CConsoleMessage::GetInstance()`
- [L554–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L554-L555) **call_expression** `CConsoleMessage::GetInstance()->Write("<string>", m_nChannel, m_szIp, m_uib.nUserNum, m_uib.szUserID )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L558) **call_expression** `CIPFilter::GetInstance()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L558) **call_expression** `CIPFilter::GetInstance()->AddIPBlock( m_szIp, true )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L559) **call_expression** `CloseClient()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L560) **call_expression** `CConsoleMessage::GetInstance()`
- [L560–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L560-L561) **call_expression** `CConsoleMessage::GetInstance()->WriteConsole( _T("<string>"),m_szIp )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L561) **call_expression** `_T("<string>")`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L562) **call_expression** `CloseClient()`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L564) **return_statement** `return msg;`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L566) **call_expression** `m_pRcvManager->getMsg(bClient)`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L566) **return_statement** `return m_pRcvManager->getMsg(bClient);`


### CNetUser::SetSocket — [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L587-L590)

`void CNetUser::SetSocket(SOCKET s)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L589) **assignment_expression** `m_Socket = s`


### CNetUser::SetCryptKey — [L592–597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L592-L597)

`void CNetUser::SetCryptKey(CRYPT_KEY ck)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L594) **call_expression** `LockOn()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L595) **assignment_expression** `m_ck = ck`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L596) **call_expression** `LockOff()`


### CNetUser::GetCryptKey — [L599–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L599-L602)

`CRYPT_KEY CNetUser::GetCryptKey()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L601) **return_statement** `return m_ck;`


### CNetUser::GetSOCKET — [L604–607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L604-L607)

`SOCKET CNetUser::GetSOCKET()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L606) **return_statement** `return m_Socket;`


### CNetUser::SetIP — [L609–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L609-L613)

`void CNetUser::SetIP( TCHAR* szIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L611) **binary_expression** `szIP == NULL`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L611) **if_statement** `if (szIP == NULL)`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L611) **return_statement** `return;`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L612) **binary_expression** `MAX_IP_LENGTH+1`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L612) **call_expression** `::StringCchCopy(m_szIp, MAX_IP_LENGTH+1, szIP)`


### CNetUser::GetIP — [L615–618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L615-L618)

`TCHAR* CNetUser::GetIP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L617) **return_statement** `return m_szIp;`


### CNetUser::SetPort — [L620–623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L620-L623)

`void CNetUser::SetPort(USHORT usPort)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L622) **assignment_expression** `m_usPort = usPort`


### CNetUser::GetPort — [L625–628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L625-L628)

`USHORT CNetUser::GetPort()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L627) **return_statement** `return m_usPort;`


### CNetUser::GspGetUserID — [L630–633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L630-L633)

`TCHAR* CNetUser::GspGetUserID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L632) **return_statement** `return m_uib.szUserID;`


### CNetUser::GspSetUserID — [L635–639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L635-L639)

`void CNetUser::GspSetUserID( const TCHAR* szGspUserID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L637) **binary_expression** `szGspUserID == NULL`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L637) **if_statement** `if (szGspUserID == NULL)`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L637) **return_statement** `return;`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L638) **call_expression** `::StringCchCopy( m_uib.szUserID, GSP_USERID, szGspUserID )`


### CNetUser::SetUserID — [L641–645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L641-L645)

`void CNetUser::SetUserID( const TCHAR* szUserID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L643) **binary_expression** `szUserID == NULL`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L643) **if_statement** `if (szUserID == NULL)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L643) **return_statement** `return;`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L644) **binary_expression** `USR_ID_LENGTH+1`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L644) **call_expression** `::StringCchCopy(m_uib.szUserID, USR_ID_LENGTH+1, szUserID)`


### CNetUser::GetUserID — [L647–650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L647-L650)

`TCHAR* CNetUser::GetUserID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L649) **return_statement** `return m_uib.szUserID;`


### CNetUser::SetUserNum — [L652–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L652-L655)

`void CNetUser::SetUserNum(int nUserNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L654) **assignment_expression** `m_uib.nUserNum = nUserNum`


### CNetUser::GetUserNum — [L657–660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L657-L660)

`int CNetUser::GetUserNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L659) **return_statement** `return m_uib.nUserNum;`


### CNetUser::SetLoginTime — [L662–665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L662-L665)

`void CNetUser::SetLoginTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L664) **assignment_expression** `m_LoginTime = CTime::GetCurrentTime()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L664) **call_expression** `CTime::GetCurrentTime()`


### CNetUser::SetNetMode — [L667–670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L667-L670)

`void CNetUser::SetNetMode(int nMode)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L669) **assignment_expression** `m_nNetMode = nMode`


### CNetUser::GetNetMode — [L672–675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L672-L675)

`int CNetUser::GetNetMode()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L674) **return_statement** `return m_nNetMode;`


### CNetUser::SetGaeaID — [L677–680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L677-L680)

`void CNetUser::SetGaeaID(DWORD dwGaeaID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L679) **assignment_expression** `m_dwGaeaID = dwGaeaID`


### CNetUser::GetGaeaID — [L682–685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L682-L685)

`DWORD CNetUser::GetGaeaID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L684) **return_statement** `return m_dwGaeaID;`


### CNetUser::SetChaNum — [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L689-L692)

`void CNetUser::SetChaNum(int nChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L691) **assignment_expression** `m_nChaNum = nChaNum`


### CNetUser::GetChaNum — [L694–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L694-L697)

`int CNetUser::GetChaNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L696) **return_statement** `return m_nChaNum;`


### CNetUser::GetLoginTime — [L699–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L699-L702)

`CTime CNetUser::GetLoginTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L701) **return_statement** `return m_LoginTime;`


### CNetUser::SetSlotAgentClient — [L746–749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L746-L749)

`void CNetUser::SetSlotAgentClient(DWORD dwSlot) // Agent 서버에서의 Client 와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L748) **assignment_expression** `m_dwSlotAgentClient = dwSlot`


### CNetUser::SetSlotAgentField — [L750–753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L750-L753)

`void CNetUser::SetSlotAgentField (DWORD dwSlot) // Agent 서버에서의 Field 서버와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L752) **assignment_expression** `m_dwSlotAgentField = dwSlot`


### CNetUser::SetSlotFieldAgent — [L756–759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L756-L759)

`void CNetUser::SetSlotFieldAgent( DWORD dwSlot )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L758) **assignment_expression** `m_dwSlotFieldAgent = dwSlot`


### CNetUser::SetSlotFieldClient — [L761–764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L761-L764)

`void CNetUser::SetSlotFieldClient(DWORD dwSlot) // Field 서버에서의 Client 와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L763) **assignment_expression** `m_dwSlotFieldClient = dwSlot`


### CNetUser::GetSlotAgentClient — [L766–769](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L766-L769)

`DWORD CNetUser::GetSlotAgentClient() // Agent 서버에서의 Client 와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L768) **return_statement** `return m_dwSlotAgentClient;`


### CNetUser::GetSlotAgentField — [L771–774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L771-L774)

`DWORD CNetUser::GetSlotAgentField () // Agent 서버에서의 Field 서버와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L773) **return_statement** `return m_dwSlotAgentField;`


### CNetUser::GetSlotFieldAgent — [L776–779](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L776-L779)

`DWORD CNetUser::GetSlotFieldAgent () // Field 서버에서의 Agent 서버와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L778) **return_statement** `return m_dwSlotFieldAgent;`


### CNetUser::GetSlotFieldClient — [L781–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L781-L784)

`DWORD CNetUser::GetSlotFieldClient() // Field 서버에서의 Client 와의 통신 슬롯`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L783) **return_statement** `return m_dwSlotFieldClient;`


### CNetUser::SetSlotType — [L786–789](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L786-L789)

`void CNetUser::SetSlotType( DWORD dwType )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L788) **assignment_expression** `m_dwSlotType = dwType`


### CNetUser::GetSlotType — [L791–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L791-L794)

`DWORD CNetUser::GetSlotType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L793) **return_statement** `return m_dwSlotType;`


### CNetUser::SetUserType — [L827–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L827-L830)

`void CNetUser::SetUserType(int nType)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L829](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L829) **assignment_expression** `m_nUserType = nType`


### CNetUser::GetUserType — [L832–835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L832-L835)

`int CNetUser::GetUserType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L834) **return_statement** `return m_nUserType;`


### CNetUser::SetChaRemain — [L837–840](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L837-L840)

`void CNetUser::SetChaRemain( WORD wNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L839) **assignment_expression** `m_wChaRemain = wNum`


### CNetUser::SetChaTestRemain — [L842–845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L842-L845)

`void CNetUser::SetChaTestRemain(WORD wNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L844) **assignment_expression** `m_wChaTestRemain = wNum`


### CNetUser::GetChaRemain — [L847–850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L847-L850)

`WORD CNetUser::GetChaRemain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L849](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L849) **return_statement** `return m_wChaRemain;`


### CNetUser::GetChaTestRemain — [L852–855](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L852-L855)

`WORD CNetUser::GetChaTestRemain()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L854) **return_statement** `return m_wChaTestRemain;`


### CNetUser::GetPremiumDate — [L857–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L857-L860)

`__time64_t CNetUser::GetPremiumDate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L859) **return_statement** `return m_tPremiumDate;`


### CNetUser::SetPremiumDate — [L862–865](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L862-L865)

`void CNetUser::SetPremiumDate(__time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L864) **assignment_expression** `m_tPremiumDate = tTime`


### CNetUser::SetChinaGameTime — [L867–870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L867-L870)

`void CNetUser::SetChinaGameTime( int nChinaGameTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L869](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L869) **assignment_expression** `m_nChinaGameTime = nChinaGameTime`


### CNetUser::SetChinaOfflineTime — [L872–875](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L872-L875)

`void CNetUser::SetChinaOfflineTime( int nChinaOfflineTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L874) **assignment_expression** `m_nChinaOfflineTime = nChinaOfflineTime`


### CNetUser::SetLastLoginDate — [L877–880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L877-L880)

`void CNetUser::SetLastLoginDate( __time64_t tTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L879) **assignment_expression** `m_tLastLoginTime = tTime`


### CNetUser::SetVTGameTime — [L882–885](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L882-L885)

`void CNetUser::SetVTGameTime( int nVTGameTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L884](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L884) **assignment_expression** `m_nVTGameTime = nVTGameTime`


### CNetUser::GetVTGameTime — [L888–891](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L888-L891)

`int CNetUser::GetVTGameTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L890) **return_statement** `return m_nVTGameTime;`


### CNetUser::GetChinaGameTime — [L893–896](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L893-L896)

`int CNetUser::GetChinaGameTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L895](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L895) **return_statement** `return m_nChinaGameTime;`


### CNetUser::GetChinaOfflineTime — [L898–901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L898-L901)

`int CNetUser::GetChinaOfflineTime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L900](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L900) **return_statement** `return m_nChinaOfflineTime;`


### CNetUser::GetLastLoginDate — [L903–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L903-L906)

`__time64_t CNetUser::GetLastLoginDate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L905) **return_statement** `return m_tLastLoginTime;`


### CNetUser::SetChinaUserAge — [L908–911](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L908-L911)

`void CNetUser::SetChinaUserAge( int nChinaUserAge )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L910](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L910) **assignment_expression** `m_nChinaUserAge = nChinaUserAge`


### CNetUser::GetChinaUserAge — [L913–916](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L913-L916)

`int CNetUser::GetChinaUserAge()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L915](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L915) **return_statement** `return m_nChinaUserAge;`


### CNetUser::GetChatBlockDate — [L918–921](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L918-L921)

`__time64_t CNetUser::GetChatBlockDate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L920) **return_statement** `return m_tChatBlockDate;`


### CNetUser::SetChatBlockDate — [L923–926](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L923-L926)

`void CNetUser::SetChatBlockDate(__time64_t tTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L925) **assignment_expression** `m_tChatBlockDate = tTime`


### CNetUser::SetChannel — [L928–941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L928-L941)

`void CNetUser::SetChannel(int nChannel)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L930) **binary_expression** `nChannel < 0`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L930) **binary_expression** `nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L930) **binary_expression** `nChannel >= MAX_CHANNEL_NUMBER`
- [L930](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L930) **if_statement** `if (nChannel < 0 \|\| nChannel >= MAX_CHANNEL_NUMBER)`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L932) **call_expression** `CConsoleMessage::GetInstance()`
- [L932–934](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L932-L934) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), nChannel)`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L933) **call_expression** `_T("<string>")`
- [L935](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L935) **return_statement** `return;`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L939) **assignment_expression** `m_nChannel = nChannel`


### CNetUser::GetChannel — [L943–946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L943-L946)

`int CNetUser::GetChannel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L945](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L945) **return_statement** `return m_nChannel;`


### CNetUser::IsAccountPass — [L948–951](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L948-L951)

`bool CNetUser::IsAccountPass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L950) **return_statement** `return m_bACCOUNT_PASS;`


### CNetUser::SetAccountPass — [L953–956](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L953-L956)

`void CNetUser::SetAccountPass(bool bPASS)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L955) **assignment_expression** `m_bACCOUNT_PASS = bPASS`


### CNetUser::IsAccountPassing — [L959–962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L959-L962)

`bool CNetUser::IsAccountPassing()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L961](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L961) **return_statement** `return m_bACCOUNT_PASSING;`


### CNetUser::SetAccountPassing — [L965–968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L965-L968)

`void CNetUser::SetAccountPassing(bool bPassing)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L967](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L967) **assignment_expression** `m_bACCOUNT_PASSING = bPassing`


### CNetUser::ThaiGetFlag — [L970–973](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L970-L973)

`WORD CNetUser::ThaiGetFlag ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L972) **return_statement** `return m_wThaiFlag;`


### CNetUser::ThaiSetFlag — [L975–978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L975-L978)

`void CNetUser::ThaiSetFlag (WORD wFlag)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L977](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L977) **assignment_expression** `m_wThaiFlag = wFlag`


### CNetUser::ThaiSetTodayPlayTime — [L980–983](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L980-L983)

`void CNetUser::ThaiSetTodayPlayTime (WORD wMinutes)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L982](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L982) **assignment_expression** `m_wThaiTodayGamePlayTime = wMinutes`


### CNetUser::ThaiIs3HourOver — [L985–1001](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L985-L1001)

`bool CNetUser::ThaiIs3HourOver (CTime& currentTime)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L987) **binary_expression** `currentTime - m_LoginTime`
- [L987](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L987) **init_declarator** `ts = currentTime - m_LoginTime`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L990) **binary_expression** `(LONGLONG) m_wThaiTodayGamePlayTime + ts.GetTotalMinutes()`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L990) **call_expression** `ts.GetTotalMinutes()`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L990) **cast_expression** `(LONGLONG) m_wThaiTodayGamePlayTime`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L990) **init_declarator** `llTotalTime = (LONGLONG) m_wThaiTodayGamePlayTime + ts.GetTotalMinutes()`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L993) **binary_expression** `llTotalTime >= THAI_LIMIT_MIN`
- [L993](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L993) **if_statement** `if (llTotalTime >= THAI_LIMIT_MIN)`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L995) **return_statement** `return true;`
- [L999](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L999) **return_statement** `return false;`


### CNetUser::addSendMsg — [L1004–1007](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1004-L1007)

`int CNetUser::addSendMsg( void* pMsg, DWORD dwSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1006) **call_expression** `m_pSendManager->addMsg(pMsg, dwSize)`
- [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1006) **return_statement** `return m_pSendManager->addMsg(pMsg, dwSize);`


### CNetUser::getSendBuffer — [L1010–1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1010-L1013)

`void* CNetUser::getSendBuffer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1012) **call_expression** `m_pSendManager->getSendBuffer()`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1012) **return_statement** `return m_pSendManager->getSendBuffer();`


### CNetUser::getSendSize — [L1016–1019](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1016-L1019)

`int CNetUser::getSendSize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1018) **call_expression** `m_pSendManager->getSendSize()`
- [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1018) **return_statement** `return m_pSendManager->getSendSize();`


### CNetUser::IncLoginAttempt — [L1066–1069](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1066-L1069)

`void CNetUser::IncLoginAttempt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1068](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1068) **update_expression** `++m_wLoginAttempt`


### CNetUser::GetLoginAttempt — [L1072–1075](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1072-L1075)

`WORD CNetUser::GetLoginAttempt()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1074) **return_statement** `return m_wLoginAttempt;`


### CNetUser::SetRandomPassNumber — [L1077–1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1077-L1087)

`void CNetUser::SetRandomPassNumber(int nNumber)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1079) **binary_expression** `nNumber > 0`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1079) **if_statement** `if (nNumber > 0)`
- [L1081](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1081) **assignment_expression** `m_nRandomPass = nNumber`
- [L1085](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1085) **assignment_expression** `m_nRandomPass = 1`


### CNetUser::GetRandomPassNumber — [L1089–1092](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1089-L1092)

`int CNetUser::GetRandomPassNumber()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1091) **return_statement** `return m_nRandomPass;`


### CNetUser::SetExtremeCreateM — [L1095–1098](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1095-L1098)

`void CNetUser::SetExtremeCreateM( int nExtremeM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1097](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1097) **assignment_expression** `m_nExtremeM = nExtremeM`


### CNetUser::SetExtremeCreateW — [L1101–1104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1101-L1104)

`void CNetUser::SetExtremeCreateW( int nExtremeW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1103) **assignment_expression** `m_nExtremeW = nExtremeW`


### CNetUser::SetExtremeCheckM — [L1107–1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1107-L1110)

`void CNetUser::SetExtremeCheckM( int nExtremeCheckM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1109) **assignment_expression** `m_nExtremeCheckM = nExtremeCheckM`


### CNetUser::SetExtremeCheckW — [L1113–1116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1113-L1116)

`void CNetUser::SetExtremeCheckW( int nExtremeCheckW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1115) **assignment_expression** `m_nExtremeCheckW = nExtremeCheckW`


### CNetUser::GetExtremeM — [L1119–1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1119-L1122)

`int CNetUser::GetExtremeM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1121) **return_statement** `return m_nExtremeM;`


### CNetUser::GetExtremeW — [L1125–1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1125-L1128)

`int CNetUser::GetExtremeW()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1127) **return_statement** `return m_nExtremeW;`


### CNetUser::GetExtremeCheckM — [L1133–1136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1133-L1136)

`int CNetUser::GetExtremeCheckM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1135) **return_statement** `return m_nExtremeCheckM;`


### CNetUser::GetExtremeCheckW — [L1138–1141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1138-L1141)

`int CNetUser::GetExtremeCheckW()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1140) **return_statement** `return m_nExtremeCheckW;`


### CNetUser::SetExtremeCreateDBM — [L1144–1147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1144-L1147)

`void CNetUser::SetExtremeCreateDBM( int nExtremeDBM )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1146) **assignment_expression** `m_nExtremeDBM = nExtremeDBM`


### CNetUser::SetExtremeCreateDBW — [L1150–1153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1150-L1153)

`void CNetUser::SetExtremeCreateDBW( int nExtremeDBW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1152) **assignment_expression** `m_nExtremeDBW = nExtremeDBW`


### CNetUser::GetExtremeDBM — [L1156–1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1156-L1159)

`int CNetUser::GetExtremeDBM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1158) **return_statement** `return m_nExtremeDBM;`


### CNetUser::GetExtremeDBW — [L1162–1165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1162-L1165)

`int CNetUser::GetExtremeDBW()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1164) **return_statement** `return m_nExtremeDBW;`


### CNetUser::SetThaiClass — [L1182–1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1182-L1185)

`void CNetUser::SetThaiClass( int nThaiCC_Class )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1184) **assignment_expression** `m_nThaiCC_Class = nThaiCC_Class`


### CNetUser::GetThaiClass — [L1188–1191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1188-L1191)

`int CNetUser::GetThaiClass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1190) **return_statement** `return m_nThaiCC_Class;`


### CNetUser::SetMyClass — [L1195–1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1195-L1198)

`void CNetUser::SetMyClass( int nMyCC_Class )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1197) **assignment_expression** `m_nMyCC_Class = nMyCC_Class`


### CNetUser::GetMyClass — [L1201–1204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1201-L1204)

`int CNetUser::GetMyClass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1203) **return_statement** `return m_nMyCC_Class;`


### CNetUser::IsRegister — [L1261–1264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1261-L1264)

`bool CNetUser::IsRegister()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1263) **return_statement** `return m_bREGISTER;`


### CNetUser::IsRegisterWait — [L1267–1270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1267-L1270)

`bool CNetUser::IsRegisterWait()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1269) **return_statement** `return m_bREGISTERWAIT;`


### CNetUser::SetRegister — [L1273–1276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1273-L1276)

`void CNetUser::SetRegister( bool bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1275) **assignment_expression** `m_bREGISTER = bSet`


### CNetUser::SetRegisterWait — [L1279–1282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1279-L1282)

`void CNetUser::SetRegisterWait( bool bSet )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1281) **assignment_expression** `m_bREGISTERWAIT = bSet`


## Global, member initializer and inline expression evidence
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L92) **init_declarator** `nCloseClientError = 0`


## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L465)
- [`AddIPBlock`](../../symbols/89.md#sym-8955d417ea7dde1e1e1774dd946ed115ccf4d74b): [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L527), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L558)
- [`CheckGarbageMsg`](../../symbols/70.md#sym-70fb949cfe8c5774de6a90c50ef8deee1c59b309): [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L551)
- [`Close`](../../symbols/bb.md#sym-bbfa773e5a63a5ea58c9b6207e608ca0120e592a): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L217)
- [`CloseClient`](../../symbols/68.md#sym-6829b5fbdc2282b65a003dfef24552a9499684b2): [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L559), [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L562)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L664)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L63), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L225), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L229), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L233), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L237), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L241), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L245), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L249), [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L260), [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471), [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491), [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L524), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L527), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L537), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L554), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L558), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L560), [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L932)
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L308), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L311), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L359)
- [`GetTotalMinutes`](../../symbols/a6.md#sym-a6c738b8e42094b9ce4fd25bee4325953a100edb): [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L990)
- [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L85)
- [`IsOnline`](../../symbols/08.md#sym-08e225df254df31e8be672c4f626bacc0c758485): [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L469), [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L535)
- [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L48), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L87), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L253), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L265), [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L596)
- [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L44), [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L213), [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L594)
- [`Reset`](../../symbols/44.md#sym-44c57abd888a66b36d4b7c902134063e4a097223): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L32), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L252), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L472), [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L538)
- [`ResetRcvBuffer`](../../symbols/0a.md#sym-0a2213b2080a9b34203735b7548db1a142599584): [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L484), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L492)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L38)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L72)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L78), [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L384), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L398), [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L413), [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L428), [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L442), [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L612), [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L638), [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L644)
- [`WSAGetLastError`](../../symbols/3e.md#sym-3eb944115a8e3aee099b4a43eb7c4407491147a6): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L62), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L104), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L222)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L63), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L225), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L229), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L233), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L237), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L241), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L245), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L249), [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471), [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491), [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L524), [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L537), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L554), [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L932)
- [`WriteConsole`](../../symbols/09.md#sym-098e18462533c861caf8dea052b07bc09d27403d): [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L260), [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L560)
- [`ZeroMemory`](../../symbols/1a.md#sym-1aa7847a2fd567615e40141f048cbb08dc3f794f): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L368), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L369)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L55), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L64), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L105), [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L261), [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L471), [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L483), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L491), [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L561), [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L933)
- [`addMsg`](../../symbols/35.md#sym-352a63286b9a5a03934d004f54cfd1de96cea6c2): [L1006](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1006)
- [`addRcvMsg`](../../symbols/71.md#sym-71b75baeb165d41475713cab379f69ad763ca9f8): [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L497)
- [`closesocket`](../../symbols/cc.md#sym-cc5f39fa327ed9878740a343e8537831634e1e7b): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L59), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L99), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L219)
- [`getGarbageMsg`](../../symbols/36.md#sym-367d13a92cb8cf3e384306ef0527b0c3ca6710a0): [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L506), [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L552)
- [`getMsg`](../../symbols/87.md#sym-870e0f80ac3ec2cfe3f78408655b8235f7abb0ae): [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L550), [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L566)
- [`getRcvSize`](../../symbols/0f.md#sym-0fbdb7bdcd27c53e44f81edf5de4df45467b066f): [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L479)
- [`getSendBuffer`](../../symbols/58.md#sym-58da1040c05687fdb0b1bb81566cd468bc41f0d6): [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1012)
- [`getSendSize`](../../symbols/1e.md#sym-1e11d0bef3a0fd805e820b3b9beed88f5e2354d5): [L1018](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L1018)
- [`getpeername`](../../symbols/98.md#sym-98f809f1adf4db9f68b8287b8c8806487d3a946a): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L77)
- [`inet_ntoa`](../../symbols/36.md#sym-369501ee3e7e99f2d10aafa6a21e9092a34aef4e): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CNetUser.cpp#L78)
