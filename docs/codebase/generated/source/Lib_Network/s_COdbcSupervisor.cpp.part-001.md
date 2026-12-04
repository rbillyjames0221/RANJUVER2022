# RanSource/Lib_Network/s_COdbcSupervisor.cpp — part 1

[Back to file index](s_COdbcSupervisor.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L2) `s_COdbcSupervisor.h` — relative-exact: [RanSource/Lib_Network/s_COdbcSupervisor.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.h)


## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`


## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L6) `#endif`


## Function list
- [L8–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L8-L17) `COdbcSupervisor::COdbcSupervisor(void) : m_nDBTimeOut( DB_RESPONSE_TIME ) , m_nPoolSize( DB_POOL_SIZE )` → [`COdbcSupervisor`](../../symbols/30.md#sym-30100b0e6cf1e6237fa1862f1f3c2e9dc8824c35)
- [L19–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L19-L35) `COdbcSupervisor::COdbcSupervisor( const TCHAR* szOdbcName, const TCHAR* szUsrID, const TCHAR* szUsrPass, const TCHAR* szDBName, int nPoolSize, int nDBTimeOut ) : m_nDBTimeOut( DB_RESPONSE_TIME ) , m_nPoolSize( DB_POOL_SIZE )` → [`COdbcSupervisor`](../../symbols/30.md#sym-30100b0e6cf1e6237fa1862f1f3c2e9dc8824c35)
- [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L37-L40) `COdbcSupervisor::~COdbcSupervisor(void)` → [`~COdbcSupervisor`](../../symbols/e7.md#sym-e7fa6837f7c17bb418cc6575cdb579c2563b3438)
- [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L42-L45) `void COdbcSupervisor::LockOn()` → [`LockOn`](../../symbols/5d.md#sym-5d59ff7971f860c0ec54b3eebc4606846e852266)
- [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L47-L50) `void COdbcSupervisor::LockOff()` → [`LockOff`](../../symbols/bc.md#sym-bc63aef8991ad4bc2dc269881b4af4ac948d395d)
- [L52–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L52-L66) `void COdbcSupervisor::SetDB( const TCHAR* szOdbcName, const TCHAR* szUsrID, const TCHAR* szUsrPass, const TCHAR* szDBName, int nPoolSize, int nDBTimeOut )` → [`SetDB`](../../symbols/b4.md#sym-b42684b5d0c1322ac906c2c47946a87e98abe7ea)
- [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L68-L71) `void COdbcSupervisor::SetOdbcName( const TCHAR* szName )` → [`SetOdbcName`](../../symbols/ac.md#sym-ac583d14a737a171de2a180f4c9f472c7d6e69c1)
- [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L73-L76) `void COdbcSupervisor::SetUserID( const TCHAR* szUsrID )` → [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926)
- [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L78-L81) `void COdbcSupervisor::SetUserPass( const TCHAR* szUsrPasswd )` → [`SetUserPass`](../../symbols/2a.md#sym-2ac1e1b9fea9b5385e6ffdc0116a2f744ddc6064)
- [L83–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L83-L86) `void COdbcSupervisor::SetDBName( const TCHAR* szDBName )` → [`SetDBName`](../../symbols/b1.md#sym-b1c7e381c83b666870a259e9a8add1daa2616b52)
- [L88–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L88-L91) `void COdbcSupervisor::SetPoolSize( int nSize )` → [`SetPoolSize`](../../symbols/2b.md#sym-2bfff41e580d843d202ec7bf6daac32f3c17e99f)
- [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L93-L96) `void COdbcSupervisor::SetResponseTime( int nTime )` → [`SetResponseTime`](../../symbols/4b.md#sym-4b91ff4d98c4db96c2f4c0537c7b553f29a9e932)
- [L98–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L98-L110) `int COdbcSupervisor::OpenDB()` → [`OpenDB`](../../symbols/a1.md#sym-a1e5815b42b2f082a06bc91081e8e85a3aa2045d)
- [L112–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L112-L180) `ODBC_STMT* COdbcSupervisor::CreateNewConnection()` → [`CreateNewConnection`](../../symbols/4f.md#sym-4fd6d4396694ad515285a5b9a99b066486d08818)
- [L182–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L182-L184) `void COdbcSupervisor::CloseDB()` → [`CloseDB`](../../symbols/48.md#sym-48a047afa1686637f36f5c8bdcdc2763f0a17721)
- [L186–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L186-L212) `ODBC_STMT* COdbcSupervisor::GetConnection()` → [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5)
- [L214–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L214-L232) `void COdbcSupervisor::FreeConnection( ODBC_STMT* hConn )` → [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299)
- [L234–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L234-L261) `int COdbcSupervisor::ExecuteSQL( std::strstream& strSQL )` → [`ExecuteSQL`](../../symbols/e8.md#sym-e8fdd6a7d9cbb1d1537567f2149c8be387b22e09)
- [L263–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L263-L288) `int COdbcSupervisor::ExecuteSQL( CString strSQL )` → [`ExecuteSQL`](../../symbols/e8.md#sym-e8fdd6a7d9cbb1d1537567f2149c8be387b22e09)
- [L290–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L290-L312) `int COdbcSupervisor::ExecuteSp( std::strstream& strSP )` → [`ExecuteSp`](../../symbols/4b.md#sym-4b63cda505b8aa4c7af4cc1cebbaf40a3f15a8ac)
- [L314–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L314-L359) `int COdbcSupervisor::ExecuteSpInt( std::strstream& strSP )` → [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d)
- [L361–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L361-L386) `int COdbcSupervisor::ExecuteSQL( const TCHAR * szSQL )` → [`ExecuteSQL`](../../symbols/e8.md#sym-e8fdd6a7d9cbb1d1537567f2149c8be387b22e09)
- [L388–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L388-L410) `int COdbcSupervisor::ExecuteSp( const TCHAR * szSP )` → [`ExecuteSp`](../../symbols/4b.md#sym-4b63cda505b8aa4c7af4cc1cebbaf40a3f15a8ac)
- [L412–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L412-L457) `int COdbcSupervisor::ExecuteSpInt( const TCHAR * szSP )` → [`ExecuteSpInt`](../../symbols/6c.md#sym-6c4927332d1ed06ae9591cfad09bd8f0c3d9ed2d)
- [L459–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L459-L529) `int COdbcSupervisor::ReadImagePet( const TCHAR* objName, int nChaNum, int nPetNum, CByteStream &ByteStream )` → [`ReadImagePet`](../../symbols/5e.md#sym-5e32d39c97a799000c8b8d46d202065295441a40)
- [L531–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L531-L601) `int COdbcSupervisor::ReadImageVehicle( const TCHAR* objName, int nVehicleNum, int nCharNum, CByteStream &ByteStream )` → [`ReadImageVehicle`](../../symbols/65.md#sym-65142a1d88e6f205e8371a68001586b4c41a716f)
- [L603–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L603-L672) `int COdbcSupervisor::ReadImage( const TCHAR* objName, int nChaNum, CByteStream &ByteStream )` → [`ReadImage`](../../symbols/e1.md#sym-e13d975785dc458d454833369c308fb1018eae5f)
- [L675–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L675-L726) `int COdbcSupervisor::ReadImage( std::strstream& strTemp, int nChaNum, CByteStream &ByteStream )` → [`ReadImage`](../../symbols/e1.md#sym-e13d975785dc458d454833369c308fb1018eae5f)
- [L728–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L728-L793) `int COdbcSupervisor::WriteImage( const TCHAR* strTemp, int nChaNum, BYTE* pData, int nSize )` → [`WriteImage`](../../symbols/12.md#sym-121a6be5359c0b79bf6beb513b8db4ff6ec80969)
- [L795–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L795-L860) `int COdbcSupervisor::WriteImage( std::strstream& strTemp, int nChaNum, BYTE* pData, int nSize )` → [`WriteImage`](../../symbols/12.md#sym-121a6be5359c0b79bf6beb513b8db4ff6ec80969)
- [L862–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L862-L868) `void COdbcSupervisor::Print( CString strMsg )` → [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L870–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L870-L873) `void COdbcSupervisor::Print( const TCHAR * szMsg )` → [`Print`](../../symbols/5b.md#sym-5b221e9c2a451799d8f37e2b9874409d5e03ab05)
- [L875–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L875-L908) `CString COdbcSupervisor::GetErrorString(SQLHSTMT hStmt)` → [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383)


### COdbcSupervisor::COdbcSupervisor — [L8–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L8-L17)

`COdbcSupervisor::COdbcSupervisor(void) : m_nDBTimeOut( DB_RESPONSE_TIME ) , m_nPoolSize( DB_POOL_SIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L12) **call_expression** `InitializeCriticalSection( &m_CriticalSection )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L13) **binary_expression** `(DB_SVR_NAME_LENGTH+1) * sizeof(TCHAR)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L13) **binary_expression** `DB_SVR_NAME_LENGTH+1`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L13) **call_expression** `memset( m_szOdbcName, 0, (DB_SVR_NAME_LENGTH+1) * sizeof(TCHAR) )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L13) **sizeof_expression** `sizeof(TCHAR)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L14) **binary_expression** `(USR_ID_LENGTH+1) * sizeof(TCHAR)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L14) **binary_expression** `USR_ID_LENGTH+1`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L14) **call_expression** `memset( m_szUsrID, 0, (USR_ID_LENGTH+1) * sizeof(TCHAR) )`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L14) **sizeof_expression** `sizeof(TCHAR)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L15) **binary_expression** `(USR_PASS_LENGTH+1) * sizeof(TCHAR)`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L15) **binary_expression** `USR_PASS_LENGTH+1`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L15) **call_expression** `memset( m_szUsrPass, 0, (USR_PASS_LENGTH+1) * sizeof(TCHAR) )`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L15) **sizeof_expression** `sizeof(TCHAR)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L16) **binary_expression** `(DB_NAME_LENGTH+1) * sizeof(TCHAR)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L16) **binary_expression** `DB_NAME_LENGTH+1`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L16) **call_expression** `memset( m_szDBName, 0, (DB_NAME_LENGTH+1) * sizeof(TCHAR) )`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L16) **sizeof_expression** `sizeof(TCHAR)`


### COdbcSupervisor::COdbcSupervisor — [L19–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L19-L35)

`COdbcSupervisor::COdbcSupervisor( const TCHAR* szOdbcName, const TCHAR* szUsrID, const TCHAR* szUsrPass, const TCHAR* szDBName, int nPoolSize, int nDBTimeOut ) : m_nDBTimeOut( DB_RESPONSE_TIME ) , m_nPoolSize( DB_POOL_SIZE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L29) **call_expression** `InitializeCriticalSection( &m_CriticalSection )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L30) **binary_expression** `(DB_SVR_NAME_LENGTH+1) * sizeof(TCHAR)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L30) **binary_expression** `DB_SVR_NAME_LENGTH+1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L30) **call_expression** `memset( m_szOdbcName, 0, (DB_SVR_NAME_LENGTH+1) * sizeof(TCHAR) )`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L30) **sizeof_expression** `sizeof(TCHAR)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L31) **binary_expression** `(USR_ID_LENGTH+1) * sizeof(TCHAR)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L31) **binary_expression** `USR_ID_LENGTH+1`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L31) **call_expression** `memset( m_szUsrID, 0, (USR_ID_LENGTH+1) * sizeof(TCHAR) )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L31) **sizeof_expression** `sizeof(TCHAR)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L32) **binary_expression** `(USR_PASS_LENGTH+1) * sizeof(TCHAR)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L32) **binary_expression** `USR_PASS_LENGTH+1`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L32) **call_expression** `memset( m_szUsrPass, 0, (USR_PASS_LENGTH+1) * sizeof(TCHAR) )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L32) **sizeof_expression** `sizeof(TCHAR)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L33) **binary_expression** `(DB_NAME_LENGTH+1) * sizeof(TCHAR)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L33) **binary_expression** `DB_NAME_LENGTH+1`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L33) **call_expression** `memset( m_szDBName, 0, (DB_NAME_LENGTH+1) * sizeof(TCHAR) )`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L33) **sizeof_expression** `sizeof(TCHAR)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L34) **call_expression** `SetDB( szOdbcName, szUsrID, szUsrPass, szDBName, nPoolSize, nDBTimeOut )`


### COdbcSupervisor::~COdbcSupervisor — [L37–40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L37-L40)

`COdbcSupervisor::~COdbcSupervisor(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L39) **call_expression** `DeleteCriticalSection( &m_CriticalSection )`


### COdbcSupervisor::LockOn — [L42–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L42-L45)

`void COdbcSupervisor::LockOn()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L44) **call_expression** `EnterCriticalSection( &m_CriticalSection )`


### COdbcSupervisor::LockOff — [L47–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L47-L50)

`void COdbcSupervisor::LockOff()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L49) **call_expression** `LeaveCriticalSection( &m_CriticalSection )`


### COdbcSupervisor::SetDB — [L52–66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L52-L66)

`void COdbcSupervisor::SetDB( const TCHAR* szOdbcName, const TCHAR* szUsrID, const TCHAR* szUsrPass, const TCHAR* szDBName, int nPoolSize, int nDBTimeOut )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L60) **call_expression** `SetOdbcName( szOdbcName )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L61) **call_expression** `SetUserID( szUsrID )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L62) **call_expression** `SetUserPass( szUsrPass )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L63) **call_expression** `SetDBName( szDBName )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L64) **call_expression** `SetPoolSize( nPoolSize )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L65) **call_expression** `SetResponseTime( nDBTimeOut )`


### COdbcSupervisor::SetOdbcName — [L68–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L68-L71)

`void COdbcSupervisor::SetOdbcName( const TCHAR* szName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L70) **binary_expression** `DB_SVR_NAME_LENGTH+1`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L70) **call_expression** `::StringCchCopy( m_szOdbcName, DB_SVR_NAME_LENGTH+1, szName )`


### COdbcSupervisor::SetUserID — [L73–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L73-L76)

`void COdbcSupervisor::SetUserID( const TCHAR* szUsrID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L75) **binary_expression** `USR_ID_LENGTH+1`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L75) **call_expression** `::StringCchCopy( m_szUsrID, USR_ID_LENGTH+1, szUsrID )`


### COdbcSupervisor::SetUserPass — [L78–81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L78-L81)

`void COdbcSupervisor::SetUserPass( const TCHAR* szUsrPasswd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L80) **binary_expression** `USR_PASS_LENGTH+1`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L80) **call_expression** `::StringCchCopy( m_szUsrPass, USR_PASS_LENGTH+<number>, szUsrPasswd )`


### COdbcSupervisor::SetDBName — [L83–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L83-L86)

`void COdbcSupervisor::SetDBName( const TCHAR* szDBName )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L85) **binary_expression** `DB_NAME_LENGTH+1`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L85) **call_expression** `::StringCchCopy( m_szDBName, DB_NAME_LENGTH+1, szDBName )`


### COdbcSupervisor::SetPoolSize — [L88–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L88-L91)

`void COdbcSupervisor::SetPoolSize( int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L90) **assignment_expression** `m_nPoolSize = nSize`


### COdbcSupervisor::SetResponseTime — [L93–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L93-L96)

`void COdbcSupervisor::SetResponseTime( int nTime )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L95) **assignment_expression** `m_nDBTimeOut = nTime`


### COdbcSupervisor::OpenDB — [L98–110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L98-L110)

`int COdbcSupervisor::OpenDB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L100) **call_expression** `CreateNewConnection()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L100) **init_declarator** `* pTemp = CreateNewConnection()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L101) **binary_expression** `pTemp == NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L101) **if_statement** `if (pTemp == NULL)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L103) **return_statement** `return DB_ERROR;`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L107) **call_expression** `FreeConnection( pTemp )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L108) **return_statement** `return DB_OK;`


### COdbcSupervisor::CreateNewConnection — [L112–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L112-L180)

`ODBC_STMT* COdbcSupervisor::CreateNewConnection()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L114) **init_declarator** `sReturn = 0`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L115) **init_declarator** `hStmt = NULL`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L117) **init_declarator** `* pOdbc = new ODBC_STMT`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L117) **new_expression** `new ODBC_STMT`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L119) **binary_expression** `pOdbc == NULL`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L119) **if_statement** `if (pOdbc == NULL)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L119) **return_statement** `return NULL;`
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L122-L125) **assignment_expression** `sReturn = ::SQLAllocHandle( SQL_HANDLE_DBC, COdbcEnv::GetInstance()->GetHandle(), (SQLHANDLE *) &pOdbc->hOdbc )`
- [L122–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L122-L125) **call_expression** `::SQLAllocHandle( SQL_HANDLE_DBC, COdbcEnv::GetInstance()->GetHandle(), (SQLHANDLE *) &pOdbc->hOdbc )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L124) **call_expression** `COdbcEnv::GetInstance()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L124) **call_expression** `COdbcEnv::GetInstance()->GetHandle()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L125) **cast_expression** `(SQLHANDLE *) &pOdbc->hOdbc`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L126) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L126) **binary_expression** `sReturn != SQL_SUCCESS`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L126) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L126) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L128) **call_expression** `CConsoleMessage::GetInstance()`
- [L128–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L128-L129) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L129) **call_expression** `_T("<string>")`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L130) **call_expression** `SAFE_DELETE( pOdbc )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L131) **call_expression** `COdbcEnv::GetInstance()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L131) **call_expression** `COdbcEnv::GetInstance()->CreateHandle()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L132) **return_statement** `return NULL;`
- [L136–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L136-L140) **assignment_expression** `sReturn = ::SQLSetConnectAttr( pOdbc->hOdbc, 5, (void*) SQL_LOGIN_TIMEOUT, 0 )`
- [L136–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L136-L140) **call_expression** `::SQLSetConnectAttr( pOdbc->hOdbc, 5, (void*) SQL_LOGIN_TIMEOUT, 0 )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L139) **cast_expression** `(void*) SQL_LOGIN_TIMEOUT`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L141) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L141) **binary_expression** `sReturn != SQL_SUCCESS`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L141) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L141) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L143) **call_expression** `CConsoleMessage::GetInstance()`
- [L143–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L143-L144) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L144) **call_expression** `_T("<string>")`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L145) **call_expression** `::SQLFreeHandle( SQL_HANDLE_DBC, pOdbc->hOdbc )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L146) **call_expression** `SAFE_DELETE( pOdbc )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L147) **return_statement** `return NULL;`
- [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L150-L157) **assignment_expression** `sReturn = ::SQLConnect( pOdbc->hOdbc, (SQLCHAR*) m_szOdbcName, SQL_NTS, (SQLCHAR*) m_szUsrID, SQL_NTS, (SQLCHAR*) m_szUsrPass, SQL_NTS )`
- [L150–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L150-L157) **call_expression** `::SQLConnect( pOdbc->hOdbc, (SQLCHAR*) m_szOdbcName, SQL_NTS, (SQLCHAR*) m_szUsrID, SQL_NTS, (SQLCHAR*) m_szUsrPass, SQL_NTS )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L152) **cast_expression** `(SQLCHAR*) m_szOdbcName`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L154) **cast_expression** `(SQLCHAR*) m_szUsrID`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L156) **cast_expression** `(SQLCHAR*) m_szUsrPass`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L159) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L159) **binary_expression** `sReturn != SQL_SUCCESS`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L159) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L159) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L161) **call_expression** `CConsoleMessage::GetInstance()`
- [L161–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L161-L162) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L162) **call_expression** `_T("<string>")`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L163) **call_expression** `::SQLFreeHandle( SQL_HANDLE_DBC, pOdbc->hOdbc )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L164) **call_expression** `SAFE_DELETE( pOdbc )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L165) **return_statement** `return NULL;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L169) **assignment_expression** `sReturn = ::SQLAllocHandle( SQL_HANDLE_STMT, pOdbc->hOdbc, (SQLHANDLE *) &pOdbc->hStmt )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L169) **call_expression** `::SQLAllocHandle( SQL_HANDLE_STMT, pOdbc->hOdbc, (SQLHANDLE *) &pOdbc->hStmt )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L169) **cast_expression** `(SQLHANDLE *) &pOdbc->hStmt`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L170) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn == SQL_SUCCESS_WITH_INFO)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L170) **binary_expression** `sReturn != SQL_SUCCESS`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L170) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L170) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn == SQL_SUCCESS_WITH_INFO) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L172) **call_expression** `CConsoleMessage::GetInstance()`
- [L172–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L172-L173) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>") )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L173) **call_expression** `_T("<string>")`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L174) **call_expression** `::SQLFreeHandle( SQL_HANDLE_DBC, pOdbc->hOdbc )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L175) **call_expression** `SAFE_DELETE( pOdbc )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L176) **return_statement** `return NULL;`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L179) **return_statement** `return pOdbc;`


### COdbcSupervisor::CloseDB — [L182–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L182-L184)

`void COdbcSupervisor::CloseDB()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### COdbcSupervisor::GetConnection — [L186–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L186-L212)

`ODBC_STMT* COdbcSupervisor::GetConnection()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L207) **init_declarator** `* pTemp = NULL`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L208) **call_expression** `LockOn()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L209) **assignment_expression** `pTemp = CreateNewConnection()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L209) **call_expression** `CreateNewConnection()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L210) **call_expression** `LockOff()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L211) **return_statement** `return pTemp;`


### COdbcSupervisor::FreeConnection — [L214–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L214-L232)

`void COdbcSupervisor::FreeConnection( ODBC_STMT* hConn )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L223) **binary_expression** `hConn == NULL`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L223) **if_statement** `if ( hConn == NULL )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L223) **return_statement** `return;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L225) **call_expression** `LockOn()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L226) **call_expression** `::SQLCloseCursor( hConn->hStmt )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L227) **call_expression** `::SQLFreeHandle( SQL_HANDLE_STMT, hConn->hStmt )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L228) **call_expression** `::SQLDisconnect( hConn->hOdbc )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L229) **call_expression** `::SQLFreeHandle( SQL_HANDLE_DBC, hConn->hOdbc )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L230) **call_expression** `SAFE_DELETE( hConn )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L231) **call_expression** `LockOff()`


### COdbcSupervisor::ExecuteSQL — [L234–261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L234-L261)

`int COdbcSupervisor::ExecuteSQL( std::strstream& strSQL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L236) **init_declarator** `* pConn = NULL`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L237) **init_declarator** `sReturn = 0`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L240) **assignment_expression** `pConn = GetConnection()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L240) **call_expression** `GetConnection()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L241) **binary_expression** `pConn == NULL`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L241) **if_statement** `if (pConn == NULL)`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L241) **return_statement** `return DB_ERROR;`
- [L243–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L243-L246) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strSQL.str(), SQL_NTS )`
- [L243–246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L243-L246) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strSQL.str(), SQL_NTS )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L245) **call_expression** `strSQL.str()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L245) **cast_expression** `(SQLCHAR*) strSQL.str()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **binary_expression** `sReturn == SQL_NO_DATA`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **binary_expression** `sReturn == SQL_SUCCESS`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L247) **if_statement** `if ( sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L249) **call_expression** `FreeConnection(pConn)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L250) **return_statement** `return DB_OK;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L255) **call_expression** `_T("<string>")`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L255) **call_expression** `strError.Format( _T("<string>"), strSQL.str() )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L255) **call_expression** `strSQL.str()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L256) **call_expression** `Print( strError )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L257) **call_expression** `GetErrorString( pConn->hStmt )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L257) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L258) **call_expression** `FreeConnection( pConn )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L259) **return_statement** `return DB_ERROR;`


### COdbcSupervisor::ExecuteSQL — [L263–288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L263-L288)

`int COdbcSupervisor::ExecuteSQL( CString strSQL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L265) **init_declarator** `* pConn = NULL`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L266) **init_declarator** `sReturn = 0`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L269) **assignment_expression** `pConn = GetConnection()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L269) **call_expression** `GetConnection()`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L270) **if_statement** `if (!pConn)`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L270) **return_statement** `return DB_ERROR;`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L270) **unary_expression** `!pConn`
- [L272–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L272-L275) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strSQL.GetString(), SQL_NTS )`
- [L272–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L272-L275) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strSQL.GetString(), SQL_NTS )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L274) **call_expression** `strSQL.GetString()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L274) **cast_expression** `(SQLCHAR*) strSQL.GetString()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **binary_expression** `sReturn == SQL_NO_DATA`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **binary_expression** `sReturn == SQL_SUCCESS`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L276) **if_statement** `if ( sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L278) **call_expression** `FreeConnection(pConn)`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L279) **return_statement** `return DB_OK;`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L283) **call_expression** `Print( strSQL.GetString() )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L283) **call_expression** `strSQL.GetString()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L284) **call_expression** `GetErrorString(pConn->hStmt)`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L284) **call_expression** `Print( GetErrorString(pConn->hStmt) )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L285) **call_expression** `FreeConnection( pConn )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L286) **return_statement** `return DB_ERROR;`


### COdbcSupervisor::ExecuteSp — [L290–312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L290-L312)

`int COdbcSupervisor::ExecuteSp( std::strstream& strSP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L292) **init_declarator** `* pConn = NULL`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L293) **init_declarator** `sReturn = 0`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L295) **assignment_expression** `pConn = GetConnection()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L295) **call_expression** `GetConnection()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L296) **if_statement** `if (!pConn)`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L296) **return_statement** `return DB_ERROR;`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L296) **unary_expression** `!pConn`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L298) **call_expression** `::SQLPrepare( pConn->hStmt,(SQLCHAR*) strSP.str(), SQL_NTS )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L298) **call_expression** `strSP.str()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L298) **cast_expression** `(SQLCHAR*) strSP.str()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L299) **assignment_expression** `sReturn = ::SQLExecute( pConn->hStmt )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L299) **call_expression** `::SQLExecute( pConn->hStmt )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L300) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L300) **binary_expression** `sReturn != SQL_SUCCESS`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L300) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L300) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L302) **call_expression** `Print( strSP.str() )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L302) **call_expression** `strSP.str()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L303) **call_expression** `GetErrorString(pConn->hStmt)`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L303) **call_expression** `Print( GetErrorString(pConn->hStmt) )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L304) **call_expression** `FreeConnection( pConn )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L305) **return_statement** `return DB_ERROR;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L309) **call_expression** `FreeConnection(pConn)`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L310) **return_statement** `return DB_OK;`


### COdbcSupervisor::ExecuteSpInt — [L314–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L314-L359)

`int COdbcSupervisor::ExecuteSpInt( std::strstream& strSP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L316) **call_expression** `GetConnection()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L316) **init_declarator** `* pConn = GetConnection()`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L317) **if_statement** `if (!pConn)`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L317) **return_statement** `return DB_ERROR;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L317) **unary_expression** `!pConn`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L319) **init_declarator** `sReturn=0`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L320) **init_declarator** `nOutput=0`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L321) **init_declarator** `nLenBuffer=SQL_NTS`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L323) **call_expression** `::SQLPrepare( pConn->hStmt, (SQLCHAR*) strSP.str(), SQL_NTS )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L323) **call_expression** `strSP.str()`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L323) **cast_expression** `(SQLCHAR*) strSP.str()`
- [L326–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L326-L336) **assignment_expression** `sReturn = ::SQLBindParameter( pConn->hStmt, 1, SQL_PARAM_OUTPUT, SQL_C_SLONG, SQL_INTEGER, 0, 0, &nOutput, 0, &nLenBuffer )`
- [L326–336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L326-L336) **call_expression** `::SQLBindParameter( pConn->hStmt, 1, SQL_PARAM_OUTPUT, SQL_C_SLONG, SQL_INTEGER, 0, 0, &nOutput, 0, &nLenBuffer )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L338) **binary_expression** `sReturn == SQL_ERROR`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L338) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_INVALID_HANDLE`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L338) **binary_expression** `sReturn == SQL_INVALID_HANDLE`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L338) **if_statement** `if ( sReturn == SQL_ERROR \|\| sReturn == SQL_INVALID_HANDLE )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L340) **call_expression** `Print( strSP.str() )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L340) **call_expression** `strSP.str()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L341) **call_expression** `Print( _T("<string>") )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L341) **call_expression** `_T("<string>")`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L342) **call_expression** `FreeConnection( pConn )`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L343) **return_statement** `return DB_ERROR;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L346) **assignment_expression** `sReturn = ::SQLExecute( pConn->hStmt )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L346) **call_expression** `::SQLExecute( pConn->hStmt )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L347) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L347) **binary_expression** `sReturn != SQL_SUCCESS`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L347) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L347) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L349) **call_expression** `Print( strSP.str() )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L349) **call_expression** `strSP.str()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L350) **call_expression** `GetErrorString( pConn->hStmt )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L350) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L351) **call_expression** `FreeConnection( pConn )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L352) **return_statement** `return DB_ERROR;`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L356) **call_expression** `FreeConnection( pConn )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L358) **return_statement** `return nOutput;`


### COdbcSupervisor::ExecuteSQL — [L361–386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L361-L386)

`int COdbcSupervisor::ExecuteSQL( const TCHAR * szSQL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L363) **init_declarator** `* pConn = NULL`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L364) **init_declarator** `sReturn = 0`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L367) **assignment_expression** `pConn = GetConnection()`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L367) **call_expression** `GetConnection()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L368) **if_statement** `if (!pConn)`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L368) **return_statement** `return DB_ERROR;`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L368) **unary_expression** `!pConn`
- [L370–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L370-L373) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szSQL, SQL_NTS )`
- [L370–373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L370-L373) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szSQL, SQL_NTS )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L372) **cast_expression** `(SQLCHAR*)szSQL`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **binary_expression** `sReturn == SQL_NO_DATA`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **binary_expression** `sReturn == SQL_SUCCESS`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **binary_expression** `sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L374) **if_statement** `if ( sReturn == SQL_SUCCESS \|\| sReturn == SQL_SUCCESS_WITH_INFO \|\| sReturn == SQL_NO_DATA )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L376) **call_expression** `FreeConnection(pConn)`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L377) **return_statement** `return DB_OK;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L381) **call_expression** `Print( szSQL )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L382) **call_expression** `GetErrorString(pConn->hStmt)`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L382) **call_expression** `Print( GetErrorString(pConn->hStmt) )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L383) **call_expression** `FreeConnection( pConn )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L384) **return_statement** `return DB_ERROR;`


### COdbcSupervisor::ExecuteSp — [L388–410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L388-L410)

`int COdbcSupervisor::ExecuteSp( const TCHAR * szSP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L390) **init_declarator** `* pConn = NULL`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L391) **init_declarator** `sReturn = 0`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L393) **assignment_expression** `pConn = GetConnection()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L393) **call_expression** `GetConnection()`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L394) **if_statement** `if (!pConn)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L394) **return_statement** `return DB_ERROR;`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L394) **unary_expression** `!pConn`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L396) **call_expression** `::SQLPrepare( pConn->hStmt,(SQLCHAR*)szSP, SQL_NTS )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L396) **cast_expression** `(SQLCHAR*)szSP`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L397) **assignment_expression** `sReturn = ::SQLExecute( pConn->hStmt )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L397) **call_expression** `::SQLExecute( pConn->hStmt )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L398) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L398) **binary_expression** `sReturn != SQL_SUCCESS`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L398) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L398) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L400) **call_expression** `Print( szSP )`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L401) **call_expression** `GetErrorString(pConn->hStmt)`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L401) **call_expression** `Print( GetErrorString(pConn->hStmt) )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L402) **call_expression** `FreeConnection( pConn )`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L403) **return_statement** `return DB_ERROR;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L407) **call_expression** `FreeConnection(pConn)`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L408) **return_statement** `return DB_OK;`


### COdbcSupervisor::ExecuteSpInt — [L412–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L412-L457)

`int COdbcSupervisor::ExecuteSpInt( const TCHAR * szSP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L414) **call_expression** `GetConnection()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L414) **init_declarator** `* pConn = GetConnection()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L415) **if_statement** `if (!pConn)`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L415) **return_statement** `return DB_ERROR;`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L415) **unary_expression** `!pConn`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L417) **init_declarator** `sReturn=0`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L418) **init_declarator** `nOutput=0`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L419) **init_declarator** `nLenBuffer=SQL_NTS`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L421) **call_expression** `::SQLPrepare( pConn->hStmt, (SQLCHAR*)szSP, SQL_NTS )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L421) **cast_expression** `(SQLCHAR*)szSP`
- [L424–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L424-L434) **assignment_expression** `sReturn = ::SQLBindParameter( pConn->hStmt, 1, SQL_PARAM_OUTPUT, SQL_C_SLONG, SQL_INTEGER, 0, 0, &nOutput, 0, &nLenBuffer )`
- [L424–434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L424-L434) **call_expression** `::SQLBindParameter( pConn->hStmt, 1, SQL_PARAM_OUTPUT, SQL_C_SLONG, SQL_INTEGER, 0, 0, &nOutput, 0, &nLenBuffer )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L436) **binary_expression** `sReturn == SQL_ERROR`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L436) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_INVALID_HANDLE`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L436) **binary_expression** `sReturn == SQL_INVALID_HANDLE`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L436) **if_statement** `if ( sReturn == SQL_ERROR \|\| sReturn == SQL_INVALID_HANDLE )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L438) **call_expression** `Print( szSP )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L439) **call_expression** `Print( _T("<string>") )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L439) **call_expression** `_T("<string>")`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L440) **call_expression** `FreeConnection( pConn )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L441) **return_statement** `return DB_ERROR;`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L444) **assignment_expression** `sReturn = ::SQLExecute( pConn->hStmt )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L444) **call_expression** `::SQLExecute( pConn->hStmt )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L445) **binary_expression** `(sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO)`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L445) **binary_expression** `sReturn != SQL_SUCCESS`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L445) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L445) **if_statement** `if ( (sReturn != SQL_SUCCESS) && (sReturn != SQL_SUCCESS_WITH_INFO) )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L447) **call_expression** `Print( szSP )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L448) **call_expression** `GetErrorString( pConn->hStmt )`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L448) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L449) **call_expression** `FreeConnection( pConn )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L450) **return_statement** `return DB_ERROR;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L454) **call_expression** `FreeConnection( pConn )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L456) **return_statement** `return nOutput;`


### COdbcSupervisor::ReadImagePet — [L459–529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L459-L529)

`int COdbcSupervisor::ReadImagePet( const TCHAR* objName, int nChaNum, int nPetNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L465) **binary_expression** `objName == NULL`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L465) **if_statement** `if (objName == NULL)`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L465) **return_statement** `return DB_ERROR;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L467) **init_declarator** `sReturn = 0`
- [L468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L468) **init_declarator** `* pConn = NULL`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L469) **init_declarator** `pBinary[DB_IMAGE_BUF_SIZE] = {0}`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L470) **init_declarator** `lSize=0`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L470) **init_declarator** `lTotalSize=0`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L472) **assignment_expression** `pConn = GetConnection()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L472) **call_expression** `GetConnection()`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L473) **if_statement** `if (!pConn)`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L473) **return_statement** `return DB_ERROR;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L473) **unary_expression** `!pConn`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L479) **init_declarator** `szTemp[128] = {0}`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L480) **call_expression** `_snprintf( szTemp, 128, "<string>", objName, nPetNum, nChaNum )`
- [L483–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L483-L486) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L483–486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L483-L486) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L485) **cast_expression** `(SQLCHAR*)szTemp`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L489) **binary_expression** `sReturn != SQL_SUCCESS`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L489) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L489) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L489) **if_statement** `if ( sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L491) **call_expression** `GetErrorString( pConn->hStmt )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L491) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L492) **call_expression** `FreeConnection( pConn )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L494) **return_statement** `return DB_ERROR;`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L497) **call_expression** `ByteStream.ClearBuffer()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L500) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L500) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L500) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L500) **while_statement** `while ( (sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L502) **while_statement** `while (1)`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L504) **call_expression** `::memset( pBinary, 0, DB_IMAGE_BUF_SIZE )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L505) **assignment_expression** `lSize = 0`
- [L506–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L506-L512) **assignment_expression** `sReturn = ::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L506–512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L506-L512) **call_expression** `::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L513) **binary_expression** `lSize > 0`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L513) **if_statement** `if (lSize > 0)`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L515) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L515) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L515) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L516) **assignment_expression** `lTotalSize += lSize`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L517) **call_expression** `ByteStream.WriteBuffer( (LPBYTE) pBinary, lSize )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L517) **cast_expression** `(LPBYTE) pBinary`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L519) **binary_expression** `lSize == 0`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L519) **binary_expression** `sReturn == SQL_NO_DATA`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L519) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L519) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L520) **break_statement** `break;`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L523) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L523) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L524) **call_expression** `ByteStream.ClearBuffer ()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L527) **call_expression** `FreeConnection(pConn)`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L528) **return_statement** `return DB_OK;`


### COdbcSupervisor::ReadImageVehicle — [L531–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L531-L601)

`int COdbcSupervisor::ReadImageVehicle( const TCHAR* objName, int nVehicleNum, int nCharNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L537) **binary_expression** `objName == NULL`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L537) **if_statement** `if (objName == NULL)`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L537) **return_statement** `return DB_ERROR;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L539) **init_declarator** `sReturn = 0`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L540) **init_declarator** `* pConn = NULL`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L541) **init_declarator** `pBinary[DB_IMAGE_BUF_SIZE] = {0}`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L542) **init_declarator** `lSize=0`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L542) **init_declarator** `lTotalSize=0`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L544) **assignment_expression** `pConn = GetConnection()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L544) **call_expression** `GetConnection()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L545) **if_statement** `if (!pConn)`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L545) **return_statement** `return DB_ERROR;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L545) **unary_expression** `!pConn`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L551) **init_declarator** `szTemp[128] = {0}`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L552) **call_expression** `_snprintf( szTemp, 128, "<string>", objName, nVehicleNum, nCharNum )`
- [L555–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L555-L558) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L555–558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L555-L558) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L557) **cast_expression** `(SQLCHAR*)szTemp`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L561) **binary_expression** `sReturn != SQL_SUCCESS`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L561) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L561) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L561) **if_statement** `if ( sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L563) **call_expression** `GetErrorString( pConn->hStmt )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L563) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L564) **call_expression** `FreeConnection( pConn )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L566) **return_statement** `return DB_ERROR;`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L569) **call_expression** `ByteStream.ClearBuffer()`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L572) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L572) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L572) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L572) **while_statement** `while ( (sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L574) **while_statement** `while (1)`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L576) **call_expression** `::memset( pBinary, 0, DB_IMAGE_BUF_SIZE )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L577) **assignment_expression** `lSize = 0`
- [L578–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L578-L584) **assignment_expression** `sReturn = ::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L578–584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L578-L584) **call_expression** `::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L585) **binary_expression** `lSize > 0`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L585) **if_statement** `if (lSize > 0)`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L587) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L587) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L587) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L588) **assignment_expression** `lTotalSize += lSize`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L589) **call_expression** `ByteStream.WriteBuffer( (LPBYTE) pBinary, lSize )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L589) **cast_expression** `(LPBYTE) pBinary`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L591) **binary_expression** `lSize == 0`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L591) **binary_expression** `sReturn == SQL_NO_DATA`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L591) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L591) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L592) **break_statement** `break;`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L595) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L595) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L596) **call_expression** `ByteStream.ClearBuffer ()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L599) **call_expression** `FreeConnection(pConn)`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L600) **return_statement** `return DB_OK;`


### COdbcSupervisor::ReadImage — [L603–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L603-L672)

`int COdbcSupervisor::ReadImage( const TCHAR* objName, int nChaNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L608) **binary_expression** `objName == NULL`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L608) **if_statement** `if (objName == NULL)`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L608) **return_statement** `return DB_ERROR;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L610) **init_declarator** `sReturn = 0`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L611) **init_declarator** `* pConn = NULL`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L612) **init_declarator** `pBinary[DB_IMAGE_BUF_SIZE] = {0}`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L613) **init_declarator** `lSize=0`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L613) **init_declarator** `lTotalSize=0`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L615) **assignment_expression** `pConn = GetConnection()`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L615) **call_expression** `GetConnection()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L616) **if_statement** `if (!pConn)`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L616) **return_statement** `return DB_ERROR;`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L616) **unary_expression** `!pConn`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L622) **init_declarator** `szTemp[128] = {0}`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L623) **call_expression** `_snprintf( szTemp, 128, "<string>", objName, nChaNum )`
- [L626–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L626-L629) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L626–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L626-L629) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*)szTemp, SQL_NTS )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L628) **cast_expression** `(SQLCHAR*)szTemp`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L632) **binary_expression** `sReturn != SQL_SUCCESS`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L632) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L632) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L632) **if_statement** `if ( sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L634) **call_expression** `GetErrorString( pConn->hStmt )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L634) **call_expression** `Print( GetErrorString( pConn->hStmt ) )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L635) **call_expression** `FreeConnection( pConn )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L637) **return_statement** `return DB_ERROR;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L640) **call_expression** `ByteStream.ClearBuffer()`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L643) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L643) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L643) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L643) **while_statement** `while ( (sReturn = ::SQLFetch(pConn->hStmt) ) != SQL_NO_DATA )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L645) **while_statement** `while (1)`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L647) **call_expression** `::memset( pBinary, 0, DB_IMAGE_BUF_SIZE )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L648) **assignment_expression** `lSize = 0`
- [L649–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L649-L655) **assignment_expression** `sReturn = ::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L649–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L649-L655) **call_expression** `::SQLGetData( pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L656) **binary_expression** `lSize > 0`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L656) **if_statement** `if (lSize > 0)`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L658) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L658) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L658) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L659) **assignment_expression** `lTotalSize += lSize`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L660) **call_expression** `ByteStream.WriteBuffer( (LPBYTE) pBinary, lSize )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L660) **cast_expression** `(LPBYTE) pBinary`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L662) **binary_expression** `lSize == 0`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L662) **binary_expression** `sReturn == SQL_NO_DATA`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L662) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L662) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L663) **break_statement** `break;`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L666) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L666) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L667) **call_expression** `ByteStream.ClearBuffer ()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L670) **call_expression** `FreeConnection(pConn)`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L671) **return_statement** `return DB_OK;`


### COdbcSupervisor::ReadImage — [L675–726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L675-L726)

`int COdbcSupervisor::ReadImage( std::strstream& strTemp, int nChaNum, CByteStream &ByteStream )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L680) **init_declarator** `sReturn = 0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L681) **init_declarator** `* pConn = NULL`
- [L682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L682) **init_declarator** `pBinary[DB_IMAGE_BUF_SIZE] = {0}`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L683) **init_declarator** `lSize=0`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L683) **init_declarator** `lTotalSize=0`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L685) **assignment_expression** `pConn = GetConnection()`
- [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L685) **call_expression** `GetConnection()`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L686) **if_statement** `if (!pConn)`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L686) **return_statement** `return DB_ERROR;`
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L686) **unary_expression** `!pConn`
- [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L689-L692) **assignment_expression** `sReturn = ::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strTemp.str(), SQL_NTS)`
- [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L689-L692) **call_expression** `::SQLExecDirect( pConn->hStmt, (SQLCHAR*) strTemp.str(), SQL_NTS)`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L691) **call_expression** `strTemp.str()`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L691) **cast_expression** `(SQLCHAR*) strTemp.str()`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L693) **binary_expression** `sReturn != SQL_SUCCESS`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L693) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L693) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L693](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L693) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L695) **call_expression** `GetErrorString(pConn->hStmt)`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L695) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L696) **call_expression** `FreeConnection(pConn)`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L697) **return_statement** `return DB_ERROR;`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L700) **call_expression** `ByteStream.ClearBuffer()`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L703) **assignment_expression** `sReturn = ::SQLFetch(pConn->hStmt)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L703) **binary_expression** `(sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L703) **call_expression** `::SQLFetch(pConn->hStmt)`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L703) **while_statement** `while ((sReturn = ::SQLFetch(pConn->hStmt)) != SQL_NO_DATA)`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L705) **while_statement** `while (1)`
- [L707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L707) **call_expression** `::memset(pBinary, 0, DB_IMAGE_BUF_SIZE)`
- [L708](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L708) **assignment_expression** `lSize = 0`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L709) **assignment_expression** `sReturn = ::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize)`
- [L709](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L709) **call_expression** `::SQLGetData(pConn->hStmt, 1, SQL_C_BINARY, pBinary, DB_IMAGE_BUF_SIZE, &lSize)`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L710) **binary_expression** `lSize > 0`
- [L710](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L710) **if_statement** `if (lSize > 0)`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L712) **assignment_expression** `lSize = DB_IMAGE_BUF_SIZE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L712) **binary_expression** `lSize > DB_IMAGE_BUF_SIZE`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L712) **if_statement** `if (lSize > DB_IMAGE_BUF_SIZE)`
- [L713](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L713) **assignment_expression** `lTotalSize += lSize`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L714) **call_expression** `ByteStream.WriteBuffer((LPBYTE) pBinary, lSize)`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L714) **cast_expression** `(LPBYTE) pBinary`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L716) **binary_expression** `lSize == 0`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L716) **binary_expression** `sReturn == SQL_NO_DATA`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L716) **binary_expression** `sReturn == SQL_NO_DATA \|\| lSize == 0`
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L716) **if_statement** `if (sReturn == SQL_NO_DATA \|\| lSize == 0)`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L717) **break_statement** `break;`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L720) **binary_expression** `lTotalSize < DB_IMAGE_MIN_SIZE`
- [L720](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L720) **if_statement** `if ( lTotalSize < DB_IMAGE_MIN_SIZE )`
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L721) **call_expression** `ByteStream.ClearBuffer ()`
- [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L724) **call_expression** `FreeConnection(pConn)`
- [L725](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L725) **return_statement** `return DB_OK;`


### COdbcSupervisor::WriteImage — [L728–793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L728-L793)

`int COdbcSupervisor::WriteImage( const TCHAR* strTemp, int nChaNum, BYTE* pData, int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L734](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L734) **init_declarator** `sReturn = 0`
- [L735](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L735) **init_declarator** `* pConn = NULL`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L737) **init_declarator** `lSize=0`
- [L737](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L737) **init_declarator** `lTotalSize=0`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L739) **assignment_expression** `pConn = GetConnection()`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L739) **call_expression** `GetConnection()`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L740) **if_statement** `if (!pConn)`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L740) **return_statement** `return DB_ERROR;`
- [L740](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L740) **unary_expression** `!pConn`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L743) **assignment_expression** `sReturn = ::SQLPrepare(pConn->hStmt, (SQLCHAR*)strTemp, SQL_NTS)`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L743) **call_expression** `::SQLPrepare(pConn->hStmt, (SQLCHAR*)strTemp, SQL_NTS)`
- [L743](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L743) **cast_expression** `(SQLCHAR*)strTemp`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L744) **binary_expression** `sReturn != SQL_SUCCESS`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L744) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L744) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L744) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L746) **call_expression** `GetErrorString(pConn->hStmt)`
- [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L746) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L747) **call_expression** `FreeConnection(pConn)`
- [L748](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L748) **return_statement** `return DB_ERROR;`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L752) **call_expression** `SQL_LEN_DATA_AT_EXEC(0)`
- [L752](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L752) **init_declarator** `cbBinaryParam = SQL_LEN_DATA_AT_EXEC(0)`
- [L754–763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L754-L763) **assignment_expression** `sReturn = ::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L754–763](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L754-L763) **call_expression** `::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L761) **cast_expression** `(SQLPOINTER) 2`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L764) **binary_expression** `sReturn != SQL_SUCCESS`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L764) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L764) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L764](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L764) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L766) **call_expression** `FreeConnection(pConn)`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L767) **return_statement** `return DB_ERROR;`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L771) **assignment_expression** `sReturn = ::SQLExecute(pConn->hStmt)`
- [L771](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L771) **call_expression** `::SQLExecute(pConn->hStmt)`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L772) **binary_expression** `sReturn == SQL_ERROR`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L772) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L772) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L772](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L772) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L774) **call_expression** `GetErrorString(pConn->hStmt)`
- [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L774) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L775) **call_expression** `FreeConnection(pConn)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L776) **return_statement** `return DB_ERROR;`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L781) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L781](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L781) **while_statement** `while (sReturn == SQL_NEED_DATA)`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L783) **assignment_expression** `sReturn = ::SQLParamData(pConn->hStmt, &pToken)`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L783) **call_expression** `::SQLParamData(pConn->hStmt, &pToken)`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L784) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L784) **if_statement** `if (sReturn == SQL_NEED_DATA)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L786) **call_expression** `::SQLPutData(pConn->hStmt, pData, (SQLINTEGER) nSize)`
- [L786](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L786) **cast_expression** `(SQLINTEGER) nSize`
- [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L791) **call_expression** `FreeConnection(pConn)`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L792) **return_statement** `return DB_OK;`


### COdbcSupervisor::WriteImage — [L795–860](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L795-L860)

`int COdbcSupervisor::WriteImage( std::strstream& strTemp, int nChaNum, BYTE* pData, int nSize )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L801](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L801) **init_declarator** `sReturn = 0`
- [L802](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L802) **init_declarator** `* pConn = NULL`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L804) **init_declarator** `lSize=0`
- [L804](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L804) **init_declarator** `lTotalSize=0`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L806) **assignment_expression** `pConn = GetConnection()`
- [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L806) **call_expression** `GetConnection()`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L807) **if_statement** `if (!pConn)`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L807) **return_statement** `return DB_ERROR;`
- [L807](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L807) **unary_expression** `!pConn`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L810) **assignment_expression** `sReturn = ::SQLPrepare(pConn->hStmt, (SQLCHAR*) strTemp.str(), SQL_NTS)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L810) **call_expression** `::SQLPrepare(pConn->hStmt, (SQLCHAR*) strTemp.str(), SQL_NTS)`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L810) **call_expression** `strTemp.str()`
- [L810](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L810) **cast_expression** `(SQLCHAR*) strTemp.str()`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L811) **binary_expression** `sReturn != SQL_SUCCESS`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L811) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L811) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L811](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L811) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L813) **call_expression** `GetErrorString(pConn->hStmt)`
- [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L813) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L814) **call_expression** `FreeConnection(pConn)`
- [L815](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L815) **return_statement** `return DB_ERROR;`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L819) **call_expression** `SQL_LEN_DATA_AT_EXEC(0)`
- [L819](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L819) **init_declarator** `cbBinaryParam = SQL_LEN_DATA_AT_EXEC(0)`
- [L821–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L821-L830) **assignment_expression** `sReturn = ::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L821–830](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L821-L830) **call_expression** `::SQLBindParameter(pConn->hStmt, 1, SQL_PARAM_INPUT, SQL_C_BINARY, SQL_LONGVARBINARY, nSize, 0, (SQLPOINTER) 2, 0, &cbBinaryParam)`
- [L828](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L828) **cast_expression** `(SQLPOINTER) 2`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L831) **binary_expression** `sReturn != SQL_SUCCESS`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L831) **binary_expression** `sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L831) **binary_expression** `sReturn != SQL_SUCCESS_WITH_INFO`
- [L831](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L831) **if_statement** `if (sReturn != SQL_SUCCESS && sReturn != SQL_SUCCESS_WITH_INFO)`
- [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L833) **call_expression** `FreeConnection(pConn)`
- [L834](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L834) **return_statement** `return DB_ERROR;`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L838) **assignment_expression** `sReturn = ::SQLExecute(pConn->hStmt)`
- [L838](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L838) **call_expression** `::SQLExecute(pConn->hStmt)`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L839) **binary_expression** `sReturn == SQL_ERROR`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L839) **binary_expression** `sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L839) **binary_expression** `sReturn == SQL_SUCCESS_WITH_INFO`
- [L839](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L839) **if_statement** `if (sReturn == SQL_ERROR \|\| sReturn == SQL_SUCCESS_WITH_INFO)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L841) **call_expression** `GetErrorString(pConn->hStmt)`
- [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L841) **call_expression** `Print(GetErrorString(pConn->hStmt))`
- [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L842) **call_expression** `FreeConnection(pConn)`
- [L843](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L843) **return_statement** `return DB_ERROR;`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L848) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L848) **while_statement** `while (sReturn == SQL_NEED_DATA)`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L850) **assignment_expression** `sReturn = ::SQLParamData(pConn->hStmt, &pToken)`
- [L850](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L850) **call_expression** `::SQLParamData(pConn->hStmt, &pToken)`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L851) **binary_expression** `sReturn == SQL_NEED_DATA`
- [L851](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L851) **if_statement** `if (sReturn == SQL_NEED_DATA)`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L853) **call_expression** `::SQLPutData(pConn->hStmt, pData, (SQLINTEGER) nSize)`
- [L853](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L853) **cast_expression** `(SQLINTEGER) nSize`
- [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L858) **call_expression** `FreeConnection(pConn)`
- [L859](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L859) **return_statement** `return DB_OK;`


### COdbcSupervisor::Print — [L862–868](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L862-L868)

`void COdbcSupervisor::Print( CString strMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867) **call_expression** `CConsoleMessage::GetInstance()`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>"), strMsg.GetString() )`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867) **call_expression** `_T("<string>")`
- [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867) **call_expression** `strMsg.GetString()`


### COdbcSupervisor::Print — [L870–873](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L870-L873)

`void COdbcSupervisor::Print( const TCHAR * szMsg )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L872) **call_expression** `CConsoleMessage::GetInstance()`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L872) **call_expression** `CConsoleMessage::GetInstance()->WriteDatabase( _T("<string>"), szMsg )`
- [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L872) **call_expression** `_T("<string>")`


### COdbcSupervisor::GetErrorString — [L875–908](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L875-L908)

`CString COdbcSupervisor::GetErrorString(SQLHSTMT hStmt)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L877](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L877) **init_declarator** `sReturn = 0`
- [L878](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L878) **init_declarator** `SqlState[6] = {0}`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L879) **binary_expression** `ODBC_ERROR_MESSAGE_LENGTH+1`
- [L879](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L879) **init_declarator** `Msg[ODBC_ERROR_MESSAGE_LENGTH+1] = {0}`
- [L880](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L880) **init_declarator** `MsgLen = 0`
- [L881](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L881) **init_declarator** `nError = 0`
- [L882](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L882) **init_declarator** `nDiag = 0`
- [L886](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L886) **call_expression** `::SQLGetDiagField(SQL_HANDLE_STMT, hStmt, 0, SQL_DIAG_NUMBER, &nDiag, 0, &MsgLen)`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L888) **assignment_expression** `nDiag=1`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L888) **for_statement** `for (nDiag=1;;nDiag++)`
- [L888](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L888) **update_expression** `nDiag++`
- [L890–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L890-L897) **assignment_expression** `sReturn = ::SQLGetDiagRec(SQL_HANDLE_STMT, hStmt, nDiag, SqlState, &nError, Msg, ODBC_ERROR_MESSAGE_LENGTH, &MsgLen)`
- [L890–897](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L890-L897) **call_expression** `::SQLGetDiagRec(SQL_HANDLE_STMT, hStmt, nDiag, SqlState, &nError, Msg, ODBC_ERROR_MESSAGE_LENGTH, &MsgLen)`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L898) **binary_expression** `sReturn == SQL_NO_DATA`
- [L898](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L898) **if_statement** `if (sReturn == SQL_NO_DATA)`
- [L899](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L899) **break_statement** `break;`
- [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L901) **call_expression** `_T("<string>")`
- [L901–904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L901-L904) **call_expression** `strTemp.Format(_T("<string>"), (LPCTSTR) SqlState, nError, (LPCTSTR) Msg)`
- [L902](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L902) **cast_expression** `(LPCTSTR) SqlState`
- [L904](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L904) **cast_expression** `(LPCTSTR) Msg`
- [L907](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L907) **return_statement** `return strTemp;`


## Call-name cross-reference candidates
- [`ClearBuffer`](../../symbols/ea.md#sym-eaee8b2b4f6198c36e09e8b48472c1a1cbe1764a): [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L497), [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L524), [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L569), [L596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L596), [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L640), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L667), [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L700), [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L721)
- [`CreateHandle`](../../symbols/17.md#sym-17a7b8c028f4dde17a2046d9654fea5839f7f749): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L131)
- [`CreateNewConnection`](../../symbols/4f.md#sym-4fd6d4396694ad515285a5b9a99b066486d08818): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L100), [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L209)
- [`DeleteCriticalSection`](../../symbols/c3.md#sym-c3deb9ae3a4fb2f2a3808ba083cc20819f585670): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L39)
- [`EnterCriticalSection`](../../symbols/ee.md#sym-ee988a94ce06a903a7e15fdcee158be2b72bdbd0): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L44)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L255), [L901](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L901)
- [`FreeConnection`](../../symbols/36.md#sym-369d4899ec284e99d7851ddccb89365c2929c299): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L107), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L249), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L258), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L278), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L285), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L304), [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L309), [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L342), [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L351), [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L356), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L376), [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L383), [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L402), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L407), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L440), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L449), [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L454), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L492), [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L527), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L564), [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L599), [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L635), [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L670), [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L696), [L724](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L724), [L747](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L747), [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L766), [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L775), [L791](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L791), [L814](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L814), [L833](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L833), [L842](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L842), [L858](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L858)
- [`GetConnection`](../../symbols/62.md#sym-620dc387f5112b751d6e840225c830fa8ce606a5): [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L240), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L269), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L295), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L316), [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L367), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L393), [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L414), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L472), [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L544), [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L615), [L685](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L685), [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L739), [L806](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L806)
- [`GetErrorString`](../../symbols/0a.md#sym-0af12959a759bbd4d81af7dd2691c5186d8b3383): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L257), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L284), [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L303), [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L350), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L382), [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L401), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L448), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L491), [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L563), [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L634), [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L695), [L746](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L746), [L774](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L774), [L813](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L813), [L841](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L841)
- [`GetHandle`](../../symbols/f6.md#sym-f6cac1ff3bd5667a781defd792d03f079330aca3): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L124)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L124), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L128), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L131), [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L143), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L161), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L172), [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867), [L872](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L872)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L274), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L283), [L867](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_COdbcSupervisor.cpp#L867)
