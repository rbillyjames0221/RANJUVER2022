# RanSource/Lib_Network/s_COdbcGameClub.cpp — part 1

[Back to file index](s_COdbcGameClub.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L2) `s_COdbcManager.h` — relative-exact: [RanSource/Lib_Network/s_COdbcManager.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcManager.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L3) `s_CDbAction.h` — relative-exact: [RanSource/Lib_Network/s_CDbAction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CDbAction.h)


## Types, fields, declarations, enumerators and macros
- [L6–7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L6-L7) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L5) `#ifdef _DEBUG`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L6) `#define new DEBUG_NEW`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L7) `#endif`


## Function list
- [L14–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L14-L33) `int COdbcManager::CreateClub( CString strClubName, DWORD dwChaNum )` → [`CreateClub`](../../symbols/95.md#sym-95a91f6406d9c9ed3808d5af9971c49388d1dfaf)
- [L40–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L40-L57) `int COdbcManager::DeleteClub( DWORD dwClub, DWORD dwChaNum )` → [`DeleteClub`](../../symbols/53.md#sym-5358d6aac74c4d6dcda2e83c729a14a88d1bcdb2)
- [L64–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L64-L81) `int COdbcManager::SetClubRank( DWORD dwClub, DWORD dwRank )` → [`SetClubRank`](../../symbols/69.md#sym-694aa3facdd6db6f343a5257c70cfc45a8dcd54c)
- [L89–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L89-L111) `int COdbcManager::SetClubDissolutionTime( DWORD dwClub, __time64_t tDiss )` → [`SetClubDissolutionTime`](../../symbols/6d.md#sym-6d5de3779c4405150982b7face5d04b988456437)
- [L119–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L119-L141) `int COdbcManager::SetClubAllianceSec( DWORD dwClub, __time64_t tSec )` → [`SetClubAllianceSec`](../../symbols/db.md#sym-dbead386a429b0ac8c32b33f4233d3539c04604b)
- [L149–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L149-L171) `int COdbcManager::SetClubAllianceDis( DWORD dwClub, __time64_t tDis )` → [`SetClubAllianceDis`](../../symbols/d4.md#sym-d4757e16f017a60854e315b071ad4e3996fbd772)
- [L179–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L179-L192) `int COdbcManager::SetClubAuthorityTime(DWORD dwClub, __time64_t tAuthority)` → [`SetClubAuthorityTime`](../../symbols/25.md#sym-2545306414a5dbb441504596ddcfd6d5573ea5fd)
- [L199–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L199-L216) `int COdbcManager::AddClubMember( DWORD dwClub, DWORD dwChaNum )` → [`AddClubMember`](../../symbols/13.md#sym-1369a847283ce5cf26b0cd857bbfbf9f5d977ef8)
- [L222–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L222-L236) `int COdbcManager::DeleteClubMember(DWORD dwChaNum)` → [`DeleteClubMember`](../../symbols/b5.md#sym-b5a760fdf29ac37ef8eeadf32f92e19e40e3a3fd)
- [L243–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L243-L316) `int COdbcManager::GetClubMember(DWORD dwClub, std::vector<GLCLUBMEMBER> &vMember)` → [`GetClubMember`](../../symbols/34.md#sym-340cd81c88a0a6421ee31c7eef3b7f7ada3639a9)
- [L323–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L323-L534) `int COdbcManager::GetClubInfo(std::vector<GLCLUBINFO> &vClub)` → [`GetClubInfo`](../../symbols/94.md#sym-944040083ffe52e862b06435d0df81a6f85e28bb)
- [L538–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L538-L593) `int COdbcManager::ReadClubMarkImage(DWORD dwClub, CByteStream &ByteStream)` → [`ReadClubMarkImage`](../../symbols/43.md#sym-4372ea0a46abc8d394618826289ac47f988340cf)
- [L597–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L597-L621) `int COdbcManager::SetClubNotice( DWORD dwClub, const TCHAR* szClubNotice )` → [`SetClubNotice`](../../symbols/31.md#sym-319eb57631afcb6ee958806c65737900f9946a6e)
- [L625–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L625-L720) `int COdbcManager::WriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize )` → [`WriteClubMarkImage`](../../symbols/f8.md#sym-f8803c8581c79ec81ed167b766da03ed4754aa93)
- [L725–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L725-L784) `int COdbcManager::GetChaGuildNum(DWORD dwChaNum)` → [`GetChaGuildNum`](../../symbols/c2.md#sym-c2c7b0379315181b35711f04ca7a84ca807d39b9)
- [L790–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L790-L811) `int COdbcManager::SetClubIncomeMoney(DWORD dwClub, LONGLONG llMoney)` → [`SetClubIncomeMoney`](../../symbols/b3.md#sym-b3e57146bd6599d2b9fa31e9c10ede32e42a815d)
- [L817–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L817-L882) `LONGLONG COdbcManager::GetClubIncomeMoney(DWORD dwClub)` → [`GetClubIncomeMoney`](../../symbols/85.md#sym-85faa7d39e112cdddead3b1d59f9d5a388be3719)
- [L888–909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L888-L909) `int COdbcManager::SetClubMoney(DWORD dwClub, LONGLONG llMoney)` → [`SetClubMoney`](../../symbols/f9.md#sym-f994e619f357bff7464cf481e6c29c675718c23b)
- [L915–980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L915-L980) `LONGLONG COdbcManager::GetClubMoney(DWORD dwClub)` → [`GetClubMoney`](../../symbols/a9.md#sym-a97c68039bec78dc80485ee6afdd500454ad7653)
- [L986–1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L986-L1047) `int COdbcManager::ReadClubStorage(DWORD dwClub, CByteStream &ByteStream)` → [`ReadClubStorage`](../../symbols/fc.md#sym-fcc8835b38888e0eb67e71cb64634c3f5e076b0d)
- [L1054–1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1054-L1139) `int COdbcManager::WriteClubStorage( DWORD dwClub, BYTE* pData, int nSize )` → [`WriteClubStorage`](../../symbols/eb.md#sym-eb56808cd75b524836f2960f1badd955c7cfbab7)
- [L1146–1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1146-L1168) `int COdbcManager::SetClubMasterFlags(DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)` → [`SetClubMasterFlags`](../../symbols/ec.md#sym-ec7953bf5d4c963f2593cc4bba177adfd57f641f)
- [L1174–1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1174-L1189) `int COdbcManager::SetClubDeputy(DWORD dwClub, DWORD dwDeputy)` → [`SetClubDeputy`](../../symbols/cf.md#sym-cf390bf224935a0c57d97b699dcdad1b9459ac98)
- [L1196–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1196-L1203) `int COdbcManager::SetClubAuthority (DWORD dwClub, DWORD dwMasterID)` → [`SetClubAuthority`](../../symbols/7e.md#sym-7e726c2aff74fdf39bdb4c1874eb3c8a35b3f310)
- [L1208–1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1208-L1271) `int COdbcManager::GetClubRegion(std::vector<GLGUID_DB> &vGUID_DB)` → [`GetClubRegion`](../../symbols/71.md#sym-71f2c9e92eedd51cc01fedb341d1397966699d25)
- [L1278–1294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1278-L1294) `int COdbcManager::SetClubRegion(DWORD dwRegionID, DWORD dwClub, float fTax)` → [`SetClubRegion`](../../symbols/4c.md#sym-4c0ad941c135f8c91ff7dfe5dc242302cf89b91e)
- [L1300–1315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1300-L1315) `int COdbcManager::DelClubRegion(DWORD dwRegionID, DWORD dwClub)` → [`DelClubRegion`](../../symbols/42.md#sym-42985d902569ea529b054bfd6840d0c29be7c684)
- [L1326–1347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1326-L1347) `int COdbcManager::SetClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`SetClubAlliance`](../../symbols/93.md#sym-935a719f111c392cecba8596ce86b516fbd9881a)
- [L1353–1374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1353-L1374) `int COdbcManager::DelClubAlliance(DWORD dwClubP, DWORD dwClubS)` → [`DelClubAlliance`](../../symbols/cc.md#sym-cca27b424dc4583ec7b802adb59cd070306f1fe8)
- [L1378–1436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1378-L1436) `int COdbcManager::GetClubAlliance ( std::vector< std::pair<DWORD,DWORD> > &vecAlliance )` → [`GetClubAlliance`](../../symbols/d0.md#sym-d09715520f055066e0fd1eccd9ea1b4f4df5c584)
- [L1444–1459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1444-L1459) `int COdbcManager::SetClubBattle( DWORD dwClubP, DWORD dwClubS, DWORD dwEndTime, int nAlliance )` → [`SetClubBattle`](../../symbols/04.md#sym-0415a24047b1ae4c7f58cd64a615baa9541784bf)
- [L1470–1497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1470-L1497) `int COdbcManager::EndClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuFlag, int nGuKillNum, int nGuDeathNum, bool bAlliance )` → [`EndClubBattle`](../../symbols/8c.md#sym-8c63ebc0f1d5e04ce4e57f04a7189b2aa38b38bd)
- [L1506–1520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1506-L1520) `int COdbcManager::SaveClubBattle( DWORD dwClubP, DWORD dwClubS, int nGuKillNum, int nGuDeathNum )` → [`SaveClubBattle`](../../symbols/ba.md#sym-bab611aca9c0a1bd7c5084b41a229e5d1c173957)
- [L1528–1543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1528-L1543) `int COdbcManager::ReSetAllianceBattle( DWORD dwClub )` → [`ReSetAllianceBattle`](../../symbols/14.md#sym-142c8cd679107f420c29c69a89791819f0438390)
- [L1551–1637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1551-L1637) `int COdbcManager::GetClubBattleInfo( DWORD dwClub, std::vector<GLCLUBBATTLE> &vBattleInfo )` → [`GetClubBattleInfo`](../../symbols/02.md#sym-021e608afebccf9476687d4f065cf96eedfd8598)


### COdbcManager::CreateClub — [L14–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L14-L33)

`int COdbcManager::CreateClub( CString strClubName, DWORD dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L24) **init_declarator** `szTemp[128] = {0}`
- [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L25-L27) **call_expression** `_snprintf( szTemp, 128, "<string>", dwChaNum, strClubName.GetString() )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L27) **call_expression** `strClubName.GetString()`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L29) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L29) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L32) **return_statement** `return nReturn;`


### COdbcManager::DeleteClub — [L40–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L40-L57)

`int COdbcManager::DeleteClub( DWORD dwClub, DWORD dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L50) **init_declarator** `szTemp[128] = {0}`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L51) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub, dwChaNum )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L53) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L53) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L56) **return_statement** `return nReturn;`


### COdbcManager::SetClubRank — [L64–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L64-L81)

`int COdbcManager::SetClubRank( DWORD dwClub, DWORD dwRank )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L74) **init_declarator** `szTemp[128] = {0}`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L75) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub, dwRank )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L77) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L77) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L80) **return_statement** `return nReturn;`


### COdbcManager::SetClubDissolutionTime — [L89–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L89-L111)

`int COdbcManager::SetClubDissolutionTime( DWORD dwClub, __time64_t tDiss )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L94) **call_expression** `cTemp.Format("<string>")`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L94) **init_declarator** `strTime = cTemp.Format("<string>")`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L102) **init_declarator** `szTemp[128] = {0}`
- [L103–105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L103-L105) **call_expression** `_snprintf( szTemp, 128, "<string>", strTime.GetString(), dwClub )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L104) **call_expression** `strTime.GetString()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L107) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L107) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L110) **return_statement** `return nReturn;`


### COdbcManager::SetClubAllianceSec — [L119–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L119-L141)

`int COdbcManager::SetClubAllianceSec( DWORD dwClub, __time64_t tSec )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L124) **call_expression** `cTemp.Format("<string>")`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L124) **init_declarator** `strTime = cTemp.Format("<string>")`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L132) **init_declarator** `szTemp[128] = {0}`
- [L133–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L133-L135) **call_expression** `_snprintf( szTemp, 128, "<string>", strTime.GetString(), dwClub )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L134) **call_expression** `strTime.GetString()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L137) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L137) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L140) **return_statement** `return nReturn;`


### COdbcManager::SetClubAllianceDis — [L149–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L149-L171)

`int COdbcManager::SetClubAllianceDis( DWORD dwClub, __time64_t tDis )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L154) **call_expression** `cTemp.Format("<string>")`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L154) **init_declarator** `strTime = cTemp.Format("<string>")`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L162) **init_declarator** `szTemp[128] = {0}`
- [L163–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L163-L165) **call_expression** `_snprintf( szTemp, 128, "<string>", strTime.GetString(), dwClub )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L164) **call_expression** `strTime.GetString()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L167) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L167) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L170) **return_statement** `return nReturn;`


### COdbcManager::SetClubAuthorityTime — [L179–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L179-L192)

`int COdbcManager::SetClubAuthorityTime(DWORD dwClub, __time64_t tAuthority)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L182) **call_expression** `cTemp.Format("<string>")`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L182) **init_declarator** `strTime = cTemp.Format("<string>")`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L184) **init_declarator** `szTemp[128] = {0}`
- [L185–187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L185-L187) **call_expression** `_snprintf( szTemp, 128, "<string>", strTime.GetString(), dwClub )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L186) **call_expression** `strTime.GetString()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L189) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L189) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L191) **return_statement** `return nReturn;`


### COdbcManager::AddClubMember — [L199–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L199-L216)

`int COdbcManager::AddClubMember( DWORD dwClub, DWORD dwChaNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L209) **init_declarator** `szTemp[128] = {0}`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L210) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub, dwChaNum )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L212) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L212) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L215) **return_statement** `return nReturn;`


### COdbcManager::DeleteClubMember — [L222–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L222-L236)

`int COdbcManager::DeleteClubMember(DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L229) **init_declarator** `szTemp[128] = {0}`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L230) **call_expression** `_snprintf( szTemp, 128, "<string>", dwChaNum )`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L232) **call_expression** `m_pGameDB->ExecuteSpInt(szTemp)`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L232) **init_declarator** `nReturn = m_pGameDB->ExecuteSpInt(szTemp)`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L235) **return_statement** `return nReturn;`


### COdbcManager::GetClubMember — [L243–316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L243-L316)

`int COdbcManager::GetClubMember(DWORD dwClub, std::vector<GLCLUBMEMBER> &vMember)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L245) **init_declarator** `sReturn = 0`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L246) **call_expression** `m_pGameDB->GetConnection()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L246) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L247) **if_statement** `if (!pConn)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L247) **return_statement** `return DB_ERROR;`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L247) **unary_expression** `!pConn`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L255) **init_declarator** `szTemp[128] = {0}`
- [L256–257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L256-L257) **call_expression** `_snprintf( szTemp, 128, "<string>" "<string>", dwClub )`
- [L259–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L259-L261) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L259–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L259-L261) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L260) **cast_expression** `(SQLCHAR*)szTemp`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L263) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L263) **binary_expression** `sReturn != SQL_SUCCESS`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L263) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L263) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L265) **call_expression** `Print(szTemp)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L266) **call_expression** `GetErrorString(pConn->hStmt)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L266) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L267) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L270) **return_statement** `return DB_ERROR;`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L273) **binary_expression** `CHR_ID_LENGTH+1`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L273) **init_declarator** `cbChaName = SQL_NTS`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L273) **init_declarator** `szChaName[CHR_ID_LENGTH+1] = {0}`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L274) **init_declarator** `cbChaNum = SQL_NTS`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L274) **init_declarator** `nChaNum = 0`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L275) **init_declarator** `cbGuPosition = SQL_NTS`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L275) **init_declarator** `nGuPosition = 0`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L277) **while_statement** `while (true)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L279) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L279) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L280) **binary_expression** `sReturn == SQL_ERROR`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L280) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L280) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L280) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L282) **call_expression** `Print(szTemp)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L283) **call_expression** `GetErrorString(pConn->hStmt)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L283) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L284) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L287) **return_statement** `return DB_ERROR;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L290) **binary_expression** `sReturn == SQL_SUCCESS`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L290) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L290) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L290) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L295) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_LONG, &nChaNum, 0, &cbChaNum)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L296) **binary_expression** `CHR_ID_LENGTH+1`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L296) **call_expression** `::SQLGetData(pConn->hStmt, 2, SQL_C_CHAR, szChaName, CHR_ID_LENGTH+1, &cbChaName)`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L297) **call_expression** `::SQLGetData(pConn->hStmt, 3, SQL_C_LONG, &nGuPosition, 0, &cbGuPosition)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L299) **binary_expression** `cbChaName != -1`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L299) **binary_expression** `cbChaName != 0`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L299) **binary_expression** `cbChaName != 0 && cbChaName != -1`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L299) **if_statement** `if (cbChaName != 0 && cbChaName != -1)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L300) **call_expression** `::StringCchCopy(sMember.m_szName, CHR_ID_LENGTH, (const TCHAR*) szChaName)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L300) **cast_expression** `(const TCHAR*) szChaName`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L301) **assignment_expression** `sMember.dwID = (DWORD) nChaNum`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L301) **cast_expression** `(DWORD) nChaNum`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L302) **assignment_expression** `sMember.m_dwFlags = (DWORD) nGuPosition`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L302) **cast_expression** `(DWORD) nGuPosition`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L304) **call_expression** `vMember.push_back(sMember)`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L308) **break_statement** `break;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L310) **call_expression** `Sleep( 0 )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L314) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L315) **return_statement** `return DB_OK;`


### COdbcManager::GetClubInfo — [L323–534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L323-L534)

`int COdbcManager::GetClubInfo(std::vector<GLCLUBINFO> &vClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L325) **init_declarator** `sReturn = 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L326) **call_expression** `m_pGameDB->GetConnection()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L326) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L327) **if_statement** `if (!pConn)`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L327) **return_statement** `return DB_ERROR;`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L327) **unary_expression** `!pConn`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L331) **init_declarator** `cbGuBattleWin=SQL_NTS`
- [L331](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L331) **init_declarator** `nGuBattleWin = 0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L332) **init_declarator** `cbGuBattleDraw=SQL_NTS`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L332) **init_declarator** `nGuBattleDraw = 0`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L333) **init_declarator** `cbGuBattleLose=SQL_NTS`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L333) **init_declarator** `nGuBattleLose = 0`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L335) **init_declarator** `cbGuAllianceBattleWin=SQL_NTS`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L335) **init_declarator** `nGuAllianceBattleWin = 0`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L336) **init_declarator** `cbGuAllianceBattleDraw=SQL_NTS`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L336) **init_declarator** `nGuAllianceBattleDraw = 0`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L337) **init_declarator** `cbGuAllianceBattleLose=SQL_NTS`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L337) **init_declarator** `nGuAllianceBattleLose = 0`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L339) **init_declarator** `cbBattleLastTime=SQL_NTS`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L341) **init_declarator** `szTemp[512] = {0}`
- [L342–346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L342-L346) **call_expression** `_snprintf( szTemp, 512, "<string>" "<string>" "<string>" "<string>" "<string>" )`
- [L348–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L348-L350) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L348–350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L348-L350) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L349) **cast_expression** `(SQLCHAR*)szTemp`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L352) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L352) **binary_expression** `sReturn != SQL_SUCCESS`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L352) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L352) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L354) **call_expression** `Print(szTemp)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L355) **call_expression** `GetErrorString(pConn->hStmt)`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L355) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L356) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L358) **return_statement** `return DB_ERROR;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L361) **binary_expression** `CHR_ID_LENGTH+1`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L361) **init_declarator** `cbChaName = SQL_NTS`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L361) **init_declarator** `szChaName[CHR_ID_LENGTH+1] = {0}`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L362) **binary_expression** `CHR_ID_LENGTH+1`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L362) **init_declarator** `cbGuName = SQL_NTS`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L362) **init_declarator** `szGuName[CHR_ID_LENGTH+1] = {0}`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L363) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L363) **init_declarator** `cbGuNotice = SQL_NTS`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L363) **init_declarator** `szGuNotice[EMCLUB_NOTICE_LEN+1]= {0}`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L365) **init_declarator** `cbGuNum=SQL_NTS`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L365) **init_declarator** `nGuNum = 0`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L366) **init_declarator** `cbChaNum=SQL_NTS`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L366) **init_declarator** `nChaNum = 0`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L367) **init_declarator** `cbGuDeputy=SQL_NTS`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L367) **init_declarator** `nGuDeputy = 0`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L368) **init_declarator** `cbGuRank=SQL_NTS`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L368) **init_declarator** `nGuRank = 0`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L369) **init_declarator** `cbGuMarkVer=SQL_NTS`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L369) **init_declarator** `nGuMarkVer= 0`
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L371) **init_declarator** `cbMakeTime = SQL_NTS`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L372) **init_declarator** `cbExpireTime = SQL_NTS`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L373) **init_declarator** `cbAuthorityTime = SQL_NTS`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L374) **init_declarator** `cbAllianceSec = SQL_NTS`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L375) **init_declarator** `cbAllianceDis = SQL_NTS`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L377) **init_declarator** `cbGuildMoney = SQL_NTS`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L377) **init_declarator** `llGuildMoney = 0`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L378) **init_declarator** `cbGuildIncomeMoney = SQL_NTS`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L378) **init_declarator** `llGuildIncomeMoney = 0`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L380) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L380) **binary_expression** `sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L380) **call_expression** `(DWORD) (sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L380) **init_declarator** `dwSize = (DWORD) (sizeof(DWORD)*EMCLUB_MARK_SX*EMCLUB_MARK_SY)`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L380) **sizeof_expression** `sizeof(DWORD)`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L383) **while_statement** `while (true)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L385) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L385) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L386) **binary_expression** `sReturn == SQL_ERROR`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L386) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L386) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L386) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L388) **call_expression** `Print(szTemp)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L389) **call_expression** `GetErrorString(pConn->hStmt)`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L389) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L390) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L392) **return_statement** `return DB_ERROR;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L395) **binary_expression** `sReturn == SQL_SUCCESS`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L395) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L395) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L395) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L400) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_LONG, &nGuNum, 0, &cbGuNum)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L401) **call_expression** `::SQLGetData(pConn->hStmt, 2, SQL_C_LONG, &nChaNum, 0, &cbChaNum)`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L402) **call_expression** `::SQLGetData(pConn->hStmt, 3, SQL_C_LONG, &nGuDeputy, 0, &cbGuDeputy)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L403) **call_expression** `::SQLGetData(pConn->hStmt, 4, SQL_C_CHAR, szChaName, CHR_ID_LENGTH, &cbChaName)`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L404) **call_expression** `::SQLGetData(pConn->hStmt, 5, SQL_C_CHAR, szGuName, CHR_ID_LENGTH, &cbGuName)`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L406) **call_expression** `::SQLGetData(pConn->hStmt, 6, SQL_C_LONG, &nGuRank, 0, &cbGuRank)`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L407) **call_expression** `::SQLGetData(pConn->hStmt, 7, SQL_C_SBIGINT, &llGuildMoney, 0, &cbGuildMoney)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L408) **call_expression** `::SQLGetData(pConn->hStmt, 8, SQL_C_SBIGINT, &llGuildIncomeMoney, 0, &cbGuildIncomeMoney)`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L409) **call_expression** `::SQLGetData(pConn->hStmt, 9, SQL_C_LONG, &nGuMarkVer, 0, &cbGuMarkVer)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L412) **call_expression** `::SQLGetData(pConn->hStmt,10, SQL_C_LONG, &nGuBattleWin, 0, &cbGuBattleWin)`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L413) **call_expression** `::SQLGetData(pConn->hStmt,11, SQL_C_LONG, &nGuBattleDraw, 0, &cbGuBattleDraw)`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L414) **call_expression** `::SQLGetData(pConn->hStmt,12, SQL_C_LONG, &nGuBattleLose, 0, &cbGuBattleLose)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L415) **call_expression** `::SQLGetData(pConn->hStmt,13, SQL_C_TYPE_TIMESTAMP, &sBattleLastTime, 0, &cbBattleLastTime)`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L417) **call_expression** `::SQLGetData(pConn->hStmt,14, SQL_C_LONG, &nGuAllianceBattleWin, 0, &cbGuAllianceBattleWin)`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L418) **call_expression** `::SQLGetData(pConn->hStmt,15, SQL_C_LONG, &nGuAllianceBattleDraw, 0, &cbGuAllianceBattleDraw)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L419) **call_expression** `::SQLGetData(pConn->hStmt,16, SQL_C_LONG, &nGuAllianceBattleLose, 0, &cbGuAllianceBattleLose)`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L421) **call_expression** `::SQLGetData(pConn->hStmt,17, SQL_C_TYPE_TIMESTAMP, &sMakeTime, 0, &cbMakeTime)`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L422) **call_expression** `::SQLGetData(pConn->hStmt,18, SQL_C_TYPE_TIMESTAMP, &sExpireTime, 0, &cbExpireTime)`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L423) **call_expression** `::SQLGetData(pConn->hStmt,19, SQL_C_TYPE_TIMESTAMP, &sAuthorityTime, 0, &cbAuthorityTime)`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L424) **call_expression** `::SQLGetData(pConn->hStmt,20, SQL_C_TYPE_TIMESTAMP, &sAllianceSec, 0, &cbAllianceSec)`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L425) **call_expression** `::SQLGetData(pConn->hStmt,21, SQL_C_TYPE_TIMESTAMP, &sAllianceDis, 0, &cbAllianceDis)`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L426) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L426) **call_expression** `::SQLGetData(pConn->hStmt,22, SQL_C_CHAR, szGuNotice, EMCLUB_NOTICE_LEN+1, &cbGuNotice)`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L428) **assignment_expression** `sCLUB.m_dwID = (DWORD) nGuNum`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L428) **cast_expression** `(DWORD) nGuNum`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L429) **assignment_expression** `sCLUB.m_dwMasterID = (DWORD) nChaNum`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L429) **cast_expression** `(DWORD) nChaNum`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L430) **assignment_expression** `sCLUB.m_dwCDCertifior = (DWORD) nGuDeputy`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L430) **cast_expression** `(DWORD) nGuDeputy`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L432) **binary_expression** `cbGuName != -1`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L432) **binary_expression** `cbGuName != 0`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L432) **binary_expression** `cbGuName != 0 && cbGuName != -1`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L432) **if_statement** `if (cbGuName != 0 && cbGuName != -1)`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L435) **call_expression** `_T("<string>")`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L435) **call_expression** `strGuName.Trim(_T("<string>"))`
- [L436–439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L436-L439) **call_expression** `::StringCchCopy( sCLUB.m_szName, CHR_ID_LENGTH, (const TCHAR*) strGuName.GetString() )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L439) **call_expression** `strGuName.GetString()`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L439) **cast_expression** `(const TCHAR*) strGuName.GetString()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L442) **binary_expression** `cbChaName != -1`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L442) **binary_expression** `cbChaName != 0`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L442) **binary_expression** `cbChaName != 0 && cbChaName != -1`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L442) **if_statement** `if (cbChaName != 0 && cbChaName != -1)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L445) **call_expression** `_T("<string>")`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L445) **call_expression** `strChaName.Trim(_T("<string>"))`
- [L446–449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L446-L449) **call_expression** `::StringCchCopy( sCLUB.m_szMasterName, CHR_ID_LENGTH, (const TCHAR*) strChaName.GetString() )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L449) **call_expression** `strChaName.GetString()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L449) **cast_expression** `(const TCHAR*) strChaName.GetString()`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L452) **binary_expression** `cbGuNotice != -1`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L452) **binary_expression** `cbGuNotice != 0`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L452) **binary_expression** `cbGuNotice != 0 && cbGuNotice != -1`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L452) **if_statement** `if (cbGuNotice != 0 && cbGuNotice != -1)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L455) **call_expression** `_T("<string>")`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L455) **call_expression** `strGuNotice.Trim(_T("<string>"))`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L456) **call_expression** `strGuNotice.Replace("<string>", "<string>")`
- [L457–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L457-L460) **call_expression** `::StringCchCopy( sCLUB.m_szNotice, EMCLUB_NOTICE_LEN+1, (const TCHAR*) strGuNotice.GetString() )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L459) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L460) **call_expression** `strGuNotice.GetString()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L460) **cast_expression** `(const TCHAR*) strGuNotice.GetString()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L463) **assignment_expression** `sCLUB.m_dwRank = (DWORD) nGuRank`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L463) **cast_expression** `(DWORD) nGuRank`
- [L464](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L464) **assignment_expression** `sCLUB.m_lnStorageMoney = llGuildMoney`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L465) **assignment_expression** `sCLUB.m_lnIncomeMoney = llGuildIncomeMoney`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L466) **assignment_expression** `sCLUB.m_dwMarkVER = (DWORD) nGuMarkVer`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L466) **cast_expression** `(DWORD) nGuMarkVer`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L469) **assignment_expression** `sCLUB.m_dwBattleWin = (DWORD) nGuBattleWin`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L469) **cast_expression** `(DWORD) nGuBattleWin`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L470) **assignment_expression** `sCLUB.m_dwBattleDraw = (DWORD) nGuBattleDraw`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L470) **cast_expression** `(DWORD) nGuBattleDraw`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L471) **assignment_expression** `sCLUB.m_dwBattleLose = (DWORD) nGuBattleLose`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L471) **cast_expression** `(DWORD) nGuBattleLose`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L473) **assignment_expression** `sCLUB.m_dwAllianceBattleWin = (DWORD) nGuAllianceBattleWin`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L473) **cast_expression** `(DWORD) nGuAllianceBattleWin`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L474) **assignment_expression** `sCLUB.m_dwAllianceBattleDraw = (DWORD) nGuAllianceBattleDraw`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L474) **cast_expression** `(DWORD) nGuAllianceBattleDraw`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L475) **assignment_expression** `sCLUB.m_dwAllianceBattleLose = (DWORD) nGuAllianceBattleLose`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L475) **cast_expression** `(DWORD) nGuAllianceBattleLose`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L478) **call_expression** `VerifyTimeValid( "<string>", "<string>", sMakeTime )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L479) **call_expression** `VerifyTimeValid( "<string>", "<string>", sExpireTime )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L480) **call_expression** `VerifyTimeValid( "<string>", "<string>", sAuthorityTime )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L481) **call_expression** `VerifyTimeValid( "<string>", "<string>", sAllianceSec )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L482) **call_expression** `VerifyTimeValid( "<string>", "<string>", sAllianceDis )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L483) **call_expression** `VerifyTimeValid( "<string>", "<string>", sBattleLastTime )`
- [L485–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L485-L486) **init_declarator** `cTemp1(sBattleLastTime.year, sBattleLastTime.month, sBattleLastTime.day, sBattleLastTime.hour, sBattleLastTime.minute, sBattleLastTime.second)`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L487) **assignment_expression** `sCLUB.m_tLastBattle = cTemp1.GetTime()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L487) **call_expression** `cTemp1.GetTime()`
- [L489–490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L489-L490) **init_declarator** `cTemp2(sMakeTime.year, sMakeTime.month, sMakeTime.day, sMakeTime.hour, sMakeTime.minute, sMakeTime.second)`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L491) **assignment_expression** `sCLUB.m_tOrganize = cTemp2.GetTime()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L491) **call_expression** `cTemp2.GetTime()`
- [L493–494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L493-L494) **init_declarator** `cTemp3(sExpireTime.year, sExpireTime.month, sExpireTime.day, sExpireTime.hour, sExpireTime.minute, sExpireTime.second)`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L495) **assignment_expression** `sCLUB.m_tDissolution = cTemp3.GetTime()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L495) **call_expression** `cTemp3.GetTime()`
- [L497–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L497-L498) **init_declarator** `cTemp4(sAllianceSec.year, sAllianceSec.month, sAllianceSec.day, sAllianceSec.hour, sAllianceSec.minute, sAllianceSec.second)`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L499) **assignment_expression** `sCLUB.m_tAllianceSec = cTemp4.GetTime()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L499) **call_expression** `cTemp4.GetTime()`
- [L501–502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L501-L502) **init_declarator** `cTemp5(sAllianceDis.year, sAllianceDis.month, sAllianceDis.day, sAllianceDis.hour, sAllianceDis.minute, sAllianceDis.second)`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L503) **assignment_expression** `sCLUB.m_tAllianceDis = cTemp5.GetTime()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L503) **call_expression** `cTemp5.GetTime()`
- [L505–506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L505-L506) **init_declarator** `cTemp6(sAuthorityTime.year, sAuthorityTime.month, sAuthorityTime.day, sAuthorityTime.hour, sAuthorityTime.minute, sAuthorityTime.second)`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L507) **assignment_expression** `sCLUB.m_tAuthority = cTemp6.GetTime()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L507) **call_expression** `cTemp6.GetTime()`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L509) **call_expression** `ByteStream.ClearBuffer()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L510) **call_expression** `ReadClubMarkImage(sCLUB.m_dwID, ByteStream)`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L510) **init_declarator** `sReturn2 = ReadClubMarkImage(sCLUB.m_dwID, ByteStream)`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L511) **binary_expression** `sReturn2 == DB_ERROR`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L511) **if_statement** `if (sReturn2 == DB_ERROR)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L516) **init_declarator** `pBuff(NULL)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L517) **call_expression** `ByteStream.GetBuffer ( pBuff, dwSize)`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L519) **call_expression** `memcpy ( sCLUB.m_aryMark, pBuff, dwSize )`
- [L521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L521) **call_expression** `ByteStream.ClearBuffer()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L523) **call_expression** `vClub.push_back(sCLUB)`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L527) **break_statement** `break;`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L529) **call_expression** `Sleep( 0 )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L532) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L533) **return_statement** `return DB_OK;`


### COdbcManager::ReadClubMarkImage — [L538–593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L538-L593)

`int COdbcManager::ReadClubMarkImage(DWORD dwClub, CByteStream &ByteStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L540) **init_declarator** `sReturn = 0`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L541) **call_expression** `m_pGameDB->GetConnection()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L541) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L542) **if_statement** `if (!pConn)`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L542) **return_statement** `return DB_ERROR;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L542) **unary_expression** `!pConn`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L544) **call_expression** `ByteStream.ClearBuffer()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L550) **init_declarator** `szTemp[128] = {0}`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L551) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L554) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L554) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L554) **cast_expression** `(SQLCHAR*)szTemp`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L555) **binary_expression** `sReturn != SQL_SUCCESS`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L555) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L555) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L555) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L557) **call_expression** `Print(szTemp)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L558) **call_expression** `GetErrorString(pConn->hStmt)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L558) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L559) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L562) **return_statement** `return DB_ERROR;`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L567) **init_declarator** `pBuffer[DB_IMAGE_BUF_SIZE] = {0}`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L568) **init_declarator** `lSize=0`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L568) **init_declarator** `lTotalSize=0`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L570) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L570) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L570) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L570) **while_statement** `while ((sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L572) **while_statement** `while (1)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L574) **call_expression** `::ZeroMemory(pBuffer, DB_IMAGE_BUF_SIZE)`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L575) **assignment_expression** `lSize = 0`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L576) **assignment_expression** `sReturn = ::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBuffer, DB_IMAGE_BUF_SIZE, &lSize)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L576) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBuffer, DB_IMAGE_BUF_SIZE, &lSize)`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L577) **binary_expression** `lSize > 0`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L577) **if_statement** `if (lSize > 0)`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L579) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L579) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L579) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L580) **assignment_expression** `lTotalSize += lSize`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L581) **call_expression** `ByteStream.WriteBuffer((LPBYTE) pBuffer, lSize)`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L581) **cast_expression** `(LPBYTE) pBuffer`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L583) **binary_expression** `lSize == 0`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L583) **binary_expression** `sReturn == SQL_NO_DATA`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L583) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L583) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L584) **break_statement** `break;`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L585) **call_expression** `Sleep( 0 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L587) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L587) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L588) **call_expression** `ByteStream.ClearBuffer ()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L589) **call_expression** `Sleep( 0 )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L591) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L592) **return_statement** `return lTotalSize;`


### COdbcManager::SetClubNotice — [L597–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L597-L621)

`int COdbcManager::SetClubNotice( DWORD dwClub, const TCHAR* szClubNotice )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L601) **binary_expression** `szClubNotice == NULL`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L601) **if_statement** `if ((szClubNotice == NULL) \|\| (strlen(szClubNotice) > EMCLUB_NOTICE_LEN+1))`
- [L601–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L601-L602) **binary_expression** `(szClubNotice == NULL) \|\| (strlen(szClubNotice) > EMCLUB_NOTICE_LEN+1)`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L602) **binary_expression** `EMCLUB_NOTICE_LEN+1`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L602) **binary_expression** `strlen(szClubNotice) > EMCLUB_NOTICE_LEN+1`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L602) **call_expression** `strlen(szClubNotice)`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L604) **call_expression** `Print("<string>")`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L605) **return_statement** `return DB_ERROR;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L614) **init_declarator** `szTemp[1024] = {0}`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L615) **call_expression** `_snprintf( szTemp, 1024, "<string>", szClubNotice, dwClub )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L617) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L617) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L620) **return_statement** `return nReturn;`


### COdbcManager::WriteClubMarkImage — [L625–720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L625-L720)

`int COdbcManager::WriteClubMarkImage( DWORD dwClub, DWORD dwMarkVer, BYTE* pData, int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **binary_expression** `(pData == NULL) \|\| (nSize < 0)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **binary_expression** `(pData == NULL) \|\| (nSize < 0) \|\| (nSize > EMCLUB_MARK_SIZE)`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **binary_expression** `nSize < 0`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **binary_expression** `nSize > EMCLUB_MARK_SIZE`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **binary_expression** `pData == NULL`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L631) **if_statement** `if ((pData == NULL) \|\| (nSize < 0) \|\| (nSize > EMCLUB_MARK_SIZE))`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L632) **return_statement** `return DB_ERROR;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L640) **init_declarator** `szTemp[128] = {0}`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L641) **call_expression** `_snprintf( szTemp, 128, "<string>", dwMarkVer, dwClub )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L643) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L648) **call_expression** `m_pGameDB->GetConnection()`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L648) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L649) **if_statement** `if (!pConn)`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L649) **return_statement** `return DB_ERROR;`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L649) **unary_expression** `!pConn`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L655) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L657) **init_declarator** `sReturn = 0`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L660) **assignment_expression** `sReturn = ::SQLPrepare(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L660) **call_expression** `::SQLPrepare(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L660) **cast_expression** `(SQLCHAR*)szTemp`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L661) **binary_expression** `sReturn != SQL_SUCCESS`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L661) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L661) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L661) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L663) **call_expression** `Print(szTemp)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L664) **call_expression** `GetErrorString(pConn->hStmt)`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L664) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L665) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L668) **return_statement** `return DB_ERROR;`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L672) **call_expression** `SQL_LEN_DATA_AT_EXEC(0)`
- [L672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L672) **init_declarator** `cbBinaryParam = SQL_LEN_DATA_AT_EXEC(0)`
- [L674–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L674-L683) **assignment_expression** `sReturn = ::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L674–683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L674-L683) **call_expression** `::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L681) **cast_expression** `(SQLPOINTER) 2`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L684) **binary_expression** `sReturn != SQL_SUCCESS`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L684) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L684) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L684) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L686) **call_expression** `Print(szTemp)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L687) **call_expression** `GetErrorString(pConn->hStmt)`
- [L687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L687) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L688) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L691) **return_statement** `return DB_ERROR;`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L695) **assignment_expression** `sReturn = ::SQLExecute(pConn->hStmt)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L695) **call_expression** `::SQLExecute(pConn->hStmt)`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L696) **binary_expression** `sReturn == SQL_ERROR`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L696) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L696) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L696) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L698) **call_expression** `Print(szTemp)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L699) **call_expression** `GetErrorString(pConn->hStmt)`
- [L699](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L699) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L700) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L703) **return_statement** `return DB_ERROR;`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L706) **init_declarator** `pToken = NULL`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L707) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L707) **while_statement** `while (sReturn == SQL_NEED_DATA)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L709) **assignment_expression** `sReturn = ::SQLParamData(pConn->hStmt, &pToken)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L709) **call_expression** `::SQLParamData(pConn->hStmt, &pToken)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L710) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L710) **if_statement** `if (sReturn == SQL_NEED_DATA)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L712) **call_expression** `::SQLPutData(pConn->hStmt, pData, (SQLINTEGER) nSize)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L712) **cast_expression** `(SQLINTEGER) nSize`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L714) **call_expression** `Sleep( 0 )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L718) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L719](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L719) **return_statement** `return DB_OK;`


### COdbcManager::GetChaGuildNum — [L725–784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L725-L784)

`int COdbcManager::GetChaGuildNum(DWORD dwChaNum)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L727) **init_declarator** `sReturn = 0`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L728) **call_expression** `m_pGameDB->GetConnection()`
- [L728](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L728) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L729) **if_statement** `if (!pConn)`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L729) **return_statement** `return DB_ERROR;`
- [L729](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L729) **unary_expression** `!pConn`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L735) **init_declarator** `szTemp[128] = {0}`
- [L736](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L736) **call_expression** `_snprintf( szTemp, 128, "<string>", dwChaNum )`
- [L738–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L738-L740) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L738–740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L738-L740) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L739) **cast_expression** `(SQLCHAR*)szTemp`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L742) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L742) **binary_expression** `sReturn != SQL_SUCCESS`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L742) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L742) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L744) **call_expression** `Print(szTemp)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L745) **call_expression** `GetErrorString(pConn->hStmt)`
- [L745](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L745) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L746) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L749) **return_statement** `return DB_ERROR;`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L752) **init_declarator** `cbGuNum=SQL_NTS`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L752) **init_declarator** `nGuNum = 0`
- [L753](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L753) **init_declarator** `nReturn = 0`
- [L755](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L755) **while_statement** `while (true)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L757) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L757](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L757) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L758) **binary_expression** `sReturn == SQL_ERROR`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L758) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L758) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L758) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L760](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L760) **call_expression** `Print(szTemp)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L761) **call_expression** `GetErrorString(pConn->hStmt)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L761) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L762](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L762) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L765](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L765) **return_statement** `return DB_ERROR;`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L768) **binary_expression** `sReturn == SQL_SUCCESS`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L768) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L768) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L768) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L771) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_LONG, &nGuNum, 0, &cbGuNum)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L772) **assignment_expression** `nReturn = nGuNum`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L776) **break_statement** `break;`
- [L778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L778) **call_expression** `Sleep( 0 )`
- [L782](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L782) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L783) **return_statement** `return nReturn;`


### COdbcManager::SetClubIncomeMoney — [L790–811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L790-L811)

`int COdbcManager::SetClubIncomeMoney(DWORD dwClub, LONGLONG llMoney)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L792) **binary_expression** `llMoney < 0`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L792) **if_statement** `if (llMoney < 0)`
- [L794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L794) **call_expression** `Print("<string>")`
- [L795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L795) **return_statement** `return DB_ERROR;`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L804) **init_declarator** `szTemp[128] = {0}`
- [L805](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L805) **call_expression** `_snprintf( szTemp, 128, "<string>", llMoney, dwClub )`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L807) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L807) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L810) **return_statement** `return nReturn;`


### COdbcManager::GetClubIncomeMoney — [L817–882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L817-L882)

`LONGLONG COdbcManager::GetClubIncomeMoney(DWORD dwClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L819) **binary_expression** `dwClub < 1`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L819) **if_statement** `if (dwClub < 1)`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L821) **call_expression** `Print(_T("<string>"))`
- [L821](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L821) **call_expression** `_T("<string>")`
- [L822](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L822) **return_statement** `return DB_ERROR;`
- [L825](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L825) **init_declarator** `sReturn = 0`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L826) **call_expression** `m_pGameDB->GetConnection()`
- [L826](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L826) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L827) **if_statement** `if (!pConn)`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L827) **return_statement** `return DB_ERROR;`
- [L827](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L827) **unary_expression** `!pConn`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L834) **init_declarator** `szTemp[128] = {0}`
- [L835](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L835) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L837–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L837-L839) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L837–839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L837-L839) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L838) **cast_expression** `(SQLCHAR*)szTemp`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L841) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L841) **binary_expression** `sReturn != SQL_SUCCESS`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L841) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L841) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L843) **call_expression** `Print(szTemp)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L844) **call_expression** `GetErrorString(pConn->hStmt)`
- [L844](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L844) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L845](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L845) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L848) **return_statement** `return DB_ERROR;`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L851) **init_declarator** `llGuMoney = 0`
- [L852](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L852) **init_declarator** `cbGuMoney = SQL_NTS`
- [L854](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L854) **while_statement** `while (true)`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L856) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L856](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L856) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L857) **binary_expression** `sReturn == SQL_ERROR`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L857) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L857) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L857](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L857) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L859) **call_expression** `Print(szTemp)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L860) **call_expression** `GetErrorString(pConn->hStmt)`
- [L860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L860) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L861](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L861) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L864](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L864) **return_statement** `return DB_ERROR;`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L867) **binary_expression** `sReturn == SQL_SUCCESS`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L867) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L867) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L867) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L870](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L870) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_SBIGINT, &llGuMoney, 0, &cbGuMoney)`
- [L874](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L874) **break_statement** `break;`
- [L876](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L876) **call_expression** `Sleep( 0 )`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L880) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L881) **return_statement** `return llGuMoney;`


### COdbcManager::SetClubMoney — [L888–909](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L888-L909)

`int COdbcManager::SetClubMoney(DWORD dwClub, LONGLONG llMoney)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L890) **binary_expression** `llMoney < 0`
- [L890](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L890) **if_statement** `if (llMoney < 0)`
- [L892](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L892) **call_expression** `Print("<string>")`
- [L893](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L893) **return_statement** `return DB_ERROR;`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L902) **init_declarator** `szTemp[128] = {0}`
- [L903](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L903) **call_expression** `_snprintf( szTemp, 128, "<string>", llMoney, dwClub )`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L905) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L905](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L905) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L908) **return_statement** `return nReturn;`


### COdbcManager::GetClubMoney — [L915–980](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L915-L980)

`LONGLONG COdbcManager::GetClubMoney(DWORD dwClub)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L917) **binary_expression** `dwClub < 1`
- [L917](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L917) **if_statement** `if (dwClub < 1)`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L919) **call_expression** `Print(_T("<string>"))`
- [L919](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L919) **call_expression** `_T("<string>")`
- [L920](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L920) **return_statement** `return DB_ERROR;`
- [L923](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L923) **init_declarator** `sReturn = 0`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L924) **call_expression** `m_pGameDB->GetConnection()`
- [L924](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L924) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L925) **if_statement** `if (!pConn)`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L925) **return_statement** `return DB_ERROR;`
- [L925](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L925) **unary_expression** `!pConn`
- [L932](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L932) **init_declarator** `szTemp[128] = {0}`
- [L933](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L933) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L935–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L935-L937) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L935–937](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L935-L937) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L936](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L936) **cast_expression** `(SQLCHAR*)szTemp`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L939) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L939) **binary_expression** `sReturn != SQL_SUCCESS`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L939) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L939](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L939) **if_statement** `if ((sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO))`
- [L941](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L941) **call_expression** `Print(szTemp)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L942) **call_expression** `GetErrorString(pConn->hStmt)`
- [L942](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L942) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L943](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L943) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L946](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L946) **return_statement** `return DB_ERROR;`
- [L949](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L949) **init_declarator** `llGuMoney = 0`
- [L950](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L950) **init_declarator** `cbGuMoney = SQL_NTS`
- [L952](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L952) **while_statement** `while (true)`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L954) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L954](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L954) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L955) **binary_expression** `sReturn == SQL_ERROR`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L955) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L955) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L955](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L955) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L957](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L957) **call_expression** `Print(szTemp)`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L958) **call_expression** `GetErrorString(pConn->hStmt)`
- [L958](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L958) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L959](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L959) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L962](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L962) **return_statement** `return DB_ERROR;`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L965) **binary_expression** `sReturn == SQL_SUCCESS`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L965) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L965) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L965](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L965) **if_statement** `if (sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L968](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L968) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_SBIGINT, &llGuMoney, 0, &cbGuMoney)`
- [L972](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L972) **break_statement** `break;`
- [L974](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L974) **call_expression** `Sleep( 0 )`
- [L978](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L978) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L979](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L979) **return_statement** `return llGuMoney;`


### COdbcManager::ReadClubStorage — [L986–1047](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L986-L1047)

`int COdbcManager::ReadClubStorage(DWORD dwClub, CByteStream &ByteStream)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L988) **binary_expression** `dwClub < 1`
- [L988](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L988) **if_statement** `if (dwClub < 1)`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L990) **call_expression** `Print(_T("<string>"))`
- [L990](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L990) **call_expression** `_T("<string>")`
- [L991](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L991) **return_statement** `return DB_ERROR;`
- [L994](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L994) **init_declarator** `sReturn = 0`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L995) **call_expression** `m_pGameDB->GetConnection()`
- [L995](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L995) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L996) **if_statement** `if (!pConn)`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L996) **return_statement** `return DB_ERROR;`
- [L996](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L996) **unary_expression** `!pConn`
- [L998](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L998) **call_expression** `ByteStream.ClearBuffer()`
- [L1004](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1004) **init_declarator** `szTemp[128] = {0}`
- [L1005](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1005) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1008) **assignment_expression** `sReturn = ::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1008) **call_expression** `::SQLExecDirect(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L1008](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1008) **cast_expression** `(SQLCHAR*)szTemp`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1009) **binary_expression** `sReturn != SQL_SUCCESS`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1009) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1009) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L1009](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1009) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L1011](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1011) **call_expression** `Print(szTemp)`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1012) **call_expression** `GetErrorString(pConn->hStmt)`
- [L1012](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1012) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L1013](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1013) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1016](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1016) **return_statement** `return DB_ERROR;`
- [L1021](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1021) **init_declarator** `pBuffer[DB_IMAGE_BUF_SIZE] = {0}`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1022) **init_declarator** `lSize=0`
- [L1022](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1022) **init_declarator** `lTotalSize=0`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1024) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1024) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1024) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L1024](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1024) **while_statement** `while ((sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA)`
- [L1026](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1026) **while_statement** `while (1)`
- [L1028](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1028) **call_expression** `::ZeroMemory(pBuffer, DB_IMAGE_BUF_SIZE)`
- [L1029](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1029) **assignment_expression** `lSize = 0`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1030) **assignment_expression** `sReturn = ::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBuffer, DB_IMAGE_BUF_SIZE, &lSize)`
- [L1030](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1030) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBuffer, DB_IMAGE_BUF_SIZE, &lSize)`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1031) **binary_expression** `lSize > 0`
- [L1031](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1031) **if_statement** `if (lSize > 0)`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1033) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1033) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L1033](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1033) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L1034](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1034) **assignment_expression** `lTotalSize += lSize`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1035) **call_expression** `ByteStream.WriteBuffer((LPBYTE) pBuffer, lSize)`
- [L1035](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1035) **cast_expression** `(LPBYTE) pBuffer`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1037) **binary_expression** `lSize == 0`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1037) **binary_expression** `sReturn == SQL_NO_DATA`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1037) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L1037](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1037) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L1038](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1038) **break_statement** `break;`
- [L1039](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1039) **call_expression** `Sleep( 0 )`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1041) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L1041](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1041) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L1042](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1042) **call_expression** `ByteStream.ClearBuffer ()`
- [L1043](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1043) **call_expression** `Sleep( 0 )`
- [L1045](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1045) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1046](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1046) **return_statement** `return lTotalSize;`


### COdbcManager::WriteClubStorage — [L1054–1139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1054-L1139)

`int COdbcManager::WriteClubStorage( DWORD dwClub, BYTE* pData, int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **binary_expression** `(pData == NULL) \|\| (nSize < 0)`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **binary_expression** `(pData == NULL) \|\| (nSize < 0) \|\| (dwClub < 1)`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **binary_expression** `dwClub < 1`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **binary_expression** `nSize < 0`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **binary_expression** `pData == NULL`
- [L1059](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1059) **if_statement** `if ((pData == NULL) \|\| (nSize < 0) \|\| (dwClub < 1))`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1061) **call_expression** `Print(_T("<string>"))`
- [L1061](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1061) **call_expression** `_T("<string>")`
- [L1062](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1062) **return_statement** `return DB_ERROR;`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1066) **call_expression** `m_pGameDB->GetConnection()`
- [L1066](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1066) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1067) **if_statement** `if (!pConn)`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1067) **return_statement** `return DB_ERROR;`
- [L1067](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1067) **unary_expression** `!pConn`
- [L1073](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1073) **init_declarator** `szTemp[128] = {0}`
- [L1074](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1074) **call_expression** `_snprintf( szTemp, 128, "<string>", dwClub )`
- [L1076](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1076) **init_declarator** `sReturn = 0`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1079) **assignment_expression** `sReturn = ::SQLPrepare(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1079) **call_expression** `::SQLPrepare(pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS)`
- [L1079](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1079) **cast_expression** `(SQLCHAR*)szTemp`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1080) **binary_expression** `sReturn != SQL_SUCCESS`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1080) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1080) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L1080](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1080) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L1082](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1082) **call_expression** `Print(szTemp)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1083) **call_expression** `GetErrorString(pConn->hStmt)`
- [L1083](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1083) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L1084](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1084) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1087](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1087) **return_statement** `return DB_ERROR;`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1091) **call_expression** `SQL_LEN_DATA_AT_EXEC(0)`
- [L1091](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1091) **init_declarator** `cbBinaryParam = SQL_LEN_DATA_AT_EXEC(0)`
- [L1093–1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1093-L1102) **assignment_expression** `sReturn = ::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L1093–1102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1093-L1102) **call_expression** `::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L1100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1100) **cast_expression** `(SQLPOINTER) 2`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1103) **binary_expression** `sReturn != SQL_SUCCESS`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1103) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1103) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L1103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1103) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L1105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1105) **call_expression** `Print(szTemp)`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1106) **call_expression** `GetErrorString(pConn->hStmt)`
- [L1106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1106) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L1107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1107) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1110) **return_statement** `return DB_ERROR;`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1114) **assignment_expression** `sReturn = ::SQLExecute(pConn->hStmt)`
- [L1114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1114) **call_expression** `::SQLExecute(pConn->hStmt)`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1115) **binary_expression** `sReturn == SQL_ERROR`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1115) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1115) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L1115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1115) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L1117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1117) **call_expression** `Print(szTemp)`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1118) **call_expression** `GetErrorString(pConn->hStmt)`
- [L1118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1118) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L1119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1119) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1122) **return_statement** `return DB_ERROR;`
- [L1125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1125) **init_declarator** `pToken = NULL`
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1126) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L1126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1126) **while_statement** `while (sReturn == SQL_NEED_DATA)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1128) **assignment_expression** `sReturn = ::SQLParamData(pConn->hStmt, &pToken)`
- [L1128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1128) **call_expression** `::SQLParamData(pConn->hStmt, &pToken)`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1129) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L1129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1129) **if_statement** `if (sReturn == SQL_NEED_DATA)`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1131) **call_expression** `::SQLPutData(pConn->hStmt, pData, (SQLINTEGER) nSize)`
- [L1131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1131) **cast_expression** `(SQLINTEGER) nSize`
- [L1133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1133) **call_expression** `Sleep( 0 )`
- [L1137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1137) **call_expression** `m_pGameDB->FreeConnection(pConn)`
- [L1138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1138) **return_statement** `return DB_OK;`


### COdbcManager::SetClubMasterFlags — [L1146–1168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1146-L1168)

`int COdbcManager::SetClubMasterFlags(DWORD dwClub, DWORD dwChaNum, DWORD dwSubMasterFlags)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1148) **binary_expression** `dwChaNum <= 0`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1148) **binary_expression** `dwClub == 0`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1148) **binary_expression** `dwClub == 0 \|\| dwChaNum <= 0`
- [L1148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1148) **if_statement** `if (dwClub == 0 \|\| dwChaNum <= 0)`
- [L1150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1150) **return_statement** `return DB_ERROR;`
- [L1159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1159) **init_declarator** `szTemp[128] = {0}`
- [L1160–1162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1160-L1162) **call_expression** `_snprintf( szTemp, 128, "<string>" "<string>", dwSubMasterFlags, dwClub, dwChaNum )`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1164) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L1164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1164) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L1167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1167) **return_statement** `return nReturn;`


### COdbcManager::SetClubDeputy — [L1174–1189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1174-L1189)

`int COdbcManager::SetClubDeputy(DWORD dwClub, DWORD dwDeputy)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1182) **init_declarator** `szTemp[128] = {0}`
- [L1183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1183) **call_expression** `_snprintf( szTemp, 128, "<string>", dwDeputy, dwClub )`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1185) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L1185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1185) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L1188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1188) **return_statement** `return nReturn;`


### COdbcManager::SetClubAuthority — [L1196–1203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1196-L1203)

`int COdbcManager::SetClubAuthority (DWORD dwClub, DWORD dwMasterID)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1198) **init_declarator** `szTemp[128] = {0}`
- [L1199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1199) **call_expression** `_snprintf( szTemp, 128, "<string>", dwMasterID, dwClub )`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1201) **call_expression** `m_pGameDB->ExecuteSQL(szTemp)`
- [L1201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1201) **init_declarator** `nReturn = m_pGameDB->ExecuteSQL(szTemp)`
- [L1202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1202) **return_statement** `return nReturn;`


### COdbcManager::GetClubRegion — [L1208–1271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1208-L1271)

`int COdbcManager::GetClubRegion(std::vector<GLGUID_DB> &vGUID_DB)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L1210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1210) **init_declarator** `sReturn = 0`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1211) **call_expression** `m_pGameDB->GetConnection()`
- [L1211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1211) **init_declarator** `* pConn = m_pGameDB->GetConnection()`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1212) **if_statement** `if (!pConn)`
- [L1212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcGameClub.cpp#L1212) **return_statement** `return DB_ERROR;`
