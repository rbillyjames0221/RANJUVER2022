# RanSource/Lib_Network/s_CWhiteRock.cpp

Source: [RanSource/Lib_Network/s_CWhiteRock.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp)

- Encoding: `cp949`; lines: 218
- Parsed function definitions: 21; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L2) `s_CWhiteRock.h` — relative-exact: [RanSource/Lib_Network/s_CWhiteRock.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.h)
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L3) `s_CConsoleMessage.h` — relative-exact: [RanSource/Lib_Network/s_CConsoleMessage.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CConsoleMessage.h)

## Types, fields, declarations, enumerators and macros
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L5) **declaration** `CWhiteRock* CWhiteRock::SelfInstance = NULL;`

## Function list
- [L7–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L7-L9) `CWhiteRock::CWhiteRock()` → [`CWhiteRock`](../../symbols/70.md#sym-707839fdbfbfa0147d962c06df266c2b2ca69eeb)
- [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L11-L13) `CWhiteRock::~CWhiteRock()` → [`~CWhiteRock`](../../symbols/0b.md#sym-0b1b11e36e879045e29adfba8c68730f54baec9e)
- [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L15-L20) `CWhiteRock* CWhiteRock::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L22-L29) `void CWhiteRock::ReleaseInstance()` → [`ReleaseInstance`](../../symbols/f0.md#sym-f00a5e45b4c0d24dc3b5433c47d477924cb021a4)
- [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L31-L36) `void CWhiteRock::init()` → [`init`](../../symbols/fd.md#sym-fd62812fbd9ec4c7f99aa4f6253fead2388eb238)
- [L38–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L38-L45) `bool CWhiteRock::SetWhiteRockXML()` → [`SetWhiteRockXML`](../../symbols/7d.md#sym-7d7a86ed3316cb246c13fad7da34a8e4951c4bd8)
- [L47–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L47-L52) `bool CWhiteRock::SetUserID( CString strUserIDPath, CString strUserID )` → [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926)
- [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L54-L58) `bool CWhiteRock::SetUserPass( CString strUserPassPath, CString strUserPass )` → [`SetUserPass`](../../symbols/2a.md#sym-2ac1e1b9fea9b5385e6ffdc0116a2f744ddc6064)
- [L60–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L60-L64) `bool CWhiteRock::SetUserIP( CString strUserIPPath, CString strUserIP )` → [`SetUserIP`](../../symbols/c3.md#sym-c3190f5a329c3f2e8fa5bb985222736a2670ee7d)
- [L66–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L66-L70) `bool CWhiteRock::SetUserUUID( CString strUserUUIDPath, CString strUserUUID )` → [`SetUserUUID`](../../symbols/1e.md#sym-1ea8f253f74e47095cda59b0ba0787da19e896c4)
- [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L72-L79) `void CWhiteRock::SetWhiteRockInfo( const TCHAR* szWRName, int nWRPort )` → [`SetWhiteRockInfo`](../../symbols/84.md#sym-84e89e3ea5054c8eeeebbae9bec021a9d5520d42)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L81-L84) `void CWhiteRock::SetLoginResult( CString& strResult )` → [`SetLoginResult`](../../symbols/28.md#sym-28bf5e8ab2fa400083860e7cc771bd917d17e383)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L86-L89) `void CWhiteRock::SetUUID( CString& strUUID )` → [`SetUUID`](../../symbols/63.md#sym-63fd500e14543efe6f5eac85a82c1be70f5882aa)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L91-L94) `void CWhiteRock::SetUserNum( int nUserNum )` → [`SetUserNum`](../../symbols/f0.md#sym-f06728d043366cf4899073df8ff8e44a623e717e)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L96-L99) `const CString& CWhiteRock::GetLoginResult()` → [`GetLoginResult`](../../symbols/24.md#sym-24ebdfe66e0daed4c31a4c4035b2be8a6713bea7)
- [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L101-L104) `const CString& CWhiteRock::GetUUID()` → [`GetUUID`](../../symbols/3a.md#sym-3ac4bf39f81a23869ebd318d2752189f06003066)
- [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L106-L109) `void CWhiteRock::SetLogoutResult( CString& strResult )` → [`SetLogoutResult`](../../symbols/c2.md#sym-c26c16edffc08c5a8b3479978a2d217a94bdc434)
- [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L111-L114) `const CString& CWhiteRock::GetLogoutResult()` → [`GetLogoutResult`](../../symbols/f0.md#sym-f097fe7fe3cc6650cb1c6307106353c4da89ce5d)
- [L116–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L116-L119) `const int CWhiteRock::GetUserNum()` → [`GetUserNum`](../../symbols/aa.md#sym-aa039c4716176987c555fed0453f86dd42528c6f)
- [L121–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L121-L181) `int CWhiteRock::SendLoginXML( const TCHAR* strUserID, const TCHAR* strUserPass, const TCHAR* strUserIP )` → [`SendLoginXML`](../../symbols/8e.md#sym-8e6cab335ab18cec718f5248fd1b2f9b33124f99)
- [L183–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L183-L218) `bool CWhiteRock::SendLogoutXML( const TCHAR* strUserUUID )` → [`SendLogoutXML`](../../symbols/a3.md#sym-a337fbf44fdae63931d490d636a87e6adaec9a42)

### CWhiteRock::CWhiteRock — [L7–9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L7-L9)

`CWhiteRock::CWhiteRock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWhiteRock::~CWhiteRock — [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L11-L13)

`CWhiteRock::~CWhiteRock()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CWhiteRock::GetInstance — [L15–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L15-L20)

`CWhiteRock* CWhiteRock::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L17) **binary_expression** `SelfInstance == NULL`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L17) **if_statement** `if (SelfInstance == NULL)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L18) **assignment_expression** `SelfInstance = new CWhiteRock()`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L18) **new_expression** `new CWhiteRock()`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L19) **return_statement** `return SelfInstance;`

### CWhiteRock::ReleaseInstance — [L22–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L22-L29)

`void CWhiteRock::ReleaseInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L24) **binary_expression** `SelfInstance != NULL`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L24) **if_statement** `if (SelfInstance != NULL)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L26) **delete_expression** `delete SelfInstance`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L27) **assignment_expression** `SelfInstance = NULL`

### CWhiteRock::init — [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L31-L36)

`void CWhiteRock::init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L33) **assignment_expression** `m_strLoginResult = "<string>"`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L34) **assignment_expression** `m_strUUID = "<string>"`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L35) **assignment_expression** `m_strLogoutResult = "<string>"`

### CWhiteRock::SetWhiteRockXML — [L38–45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L38-L45)

`bool CWhiteRock::SetWhiteRockXML()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L40) **call_expression** `m_cWhiteRockLogin.LoadXml( "<string>" )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L40) **if_statement** `if( !m_cWhiteRockLogin.LoadXml( "<string>" ) )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L40) **return_statement** `return false;`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L40) **unary_expression** `!m_cWhiteRockLogin.LoadXml( "<string>" )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L42) **call_expression** `m_cWhiteRockLogout.LoadXml( "<string>" )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L42) **if_statement** `if( !m_cWhiteRockLogout.LoadXml( "<string>" ) )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L42) **return_statement** `return false;`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L42) **unary_expression** `!m_cWhiteRockLogout.LoadXml( "<string>" )`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L44) **return_statement** `return true;`

### CWhiteRock::SetUserID — [L47–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L47-L52)

`bool CWhiteRock::SetUserID( CString strUserIDPath, CString strUserID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L50) **call_expression** `m_cWhiteRockLogin.SetData( strUserIDPath, strUserID )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L50) **if_statement** `if( !m_cWhiteRockLogin.SetData( strUserIDPath, strUserID ) )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L50) **return_statement** `return false;`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L50) **unary_expression** `!m_cWhiteRockLogin.SetData( strUserIDPath, strUserID )`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L51) **return_statement** `return true;`

### CWhiteRock::SetUserPass — [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L54-L58)

`bool CWhiteRock::SetUserPass( CString strUserPassPath, CString strUserPass )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L56) **call_expression** `m_cWhiteRockLogin.SetData( strUserPassPath, strUserPass )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L56) **if_statement** `if( !m_cWhiteRockLogin.SetData( strUserPassPath, strUserPass ) )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L56) **return_statement** `return false;`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L56) **unary_expression** `!m_cWhiteRockLogin.SetData( strUserPassPath, strUserPass )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L57) **return_statement** `return true;`

### CWhiteRock::SetUserIP — [L60–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L60-L64)

`bool CWhiteRock::SetUserIP( CString strUserIPPath, CString strUserIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L62) **call_expression** `m_cWhiteRockLogin.SetData( strUserIPPath, strUserIP )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L62) **if_statement** `if( !m_cWhiteRockLogin.SetData( strUserIPPath, strUserIP ) )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L62) **return_statement** `return false;`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L62) **unary_expression** `!m_cWhiteRockLogin.SetData( strUserIPPath, strUserIP )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L63) **return_statement** `return true;`

### CWhiteRock::SetUserUUID — [L66–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L66-L70)

`bool CWhiteRock::SetUserUUID( CString strUserUUIDPath, CString strUserUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L68) **call_expression** `m_cWhiteRockLogout.SetData( strUserUUIDPath, strUserUUID )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L68) **if_statement** `if( !m_cWhiteRockLogout.SetData( strUserUUIDPath, strUserUUID ) )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L68) **return_statement** `return false;`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L68) **unary_expression** `!m_cWhiteRockLogout.SetData( strUserUUIDPath, strUserUUID )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L69) **return_statement** `return true;`

### CWhiteRock::SetWhiteRockInfo — [L72–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L72-L79)

`void CWhiteRock::SetWhiteRockInfo( const TCHAR* szWRName, int nWRPort )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L74) **assignment_expression** `m_sWhiteRockName = szWRName`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L75) **assignment_expression** `m_nWhiteRockPort = nWRPort`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L77) **call_expression** `m_cHttpPatch.SetServer( szWRName )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L78) **call_expression** `m_cHttpPatch.SetPort( nWRPort )`

### CWhiteRock::SetLoginResult — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L81-L84)

`void CWhiteRock::SetLoginResult( CString& strResult )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L83) **assignment_expression** `m_strLoginResult = strResult`

### CWhiteRock::SetUUID — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L86-L89)

`void CWhiteRock::SetUUID( CString& strUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L88) **assignment_expression** `m_strUUID = strUUID`

### CWhiteRock::SetUserNum — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L91-L94)

`void CWhiteRock::SetUserNum( int nUserNum )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L93) **assignment_expression** `m_nUserNum = nUserNum`

### CWhiteRock::GetLoginResult — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L96-L99)

`const CString& CWhiteRock::GetLoginResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L98) **return_statement** `return m_strLoginResult;`

### CWhiteRock::GetUUID — [L101–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L101-L104)

`const CString& CWhiteRock::GetUUID()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L103) **return_statement** `return m_strUUID;`

### CWhiteRock::SetLogoutResult — [L106–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L106-L109)

`void CWhiteRock::SetLogoutResult( CString& strResult )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L108) **assignment_expression** `m_strLogoutResult = strResult`

### CWhiteRock::GetLogoutResult — [L111–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L111-L114)

`const CString& CWhiteRock::GetLogoutResult()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L113) **return_statement** `return m_strLogoutResult;`

### CWhiteRock::GetUserNum — [L116–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L116-L119)

`const int CWhiteRock::GetUserNum()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L118) **return_statement** `return m_nUserNum;`

### CWhiteRock::SendLoginXML — [L121–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L121-L181)

`int CWhiteRock::SendLoginXML( const TCHAR* strUserID, const TCHAR* strUserPass, const TCHAR* strUserIP )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L123) **call_expression** `init()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L131) **init_declarator** `strPath = "<string>"`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L132) **init_declarator** `nResult = 0`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L134) **assignment_expression** `UserID = strUserID`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L135) **assignment_expression** `UserPass = strUserPass`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L137) **assignment_expression** `UserIP = strUserIP`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L140) **call_expression** `SetUserID( "<string>", UserID )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L141) **call_expression** `SetUserPass( "<string>", UserPass )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L142) **call_expression** `SetUserIP( "<string>", UserIP )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L144) **assignment_expression** `strLoginXML = "<string>"`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L145) **assignment_expression** `strLoginXML += m_cWhiteRockLogin.GetXmlString()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L145) **call_expression** `m_cWhiteRockLogin.GetXmlString()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L147) **call_expression** `m_cHttpPatch.SendData( strPath, strLoginXML, strReceive )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L147) **if_statement** `if( !m_cHttpPatch.SendData( strPath, strLoginXML, strReceive ) )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L147) **return_statement** `return nResult;`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L147) **unary_expression** `!m_cHttpPatch.SendData( strPath, strLoginXML, strReceive )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L149) **call_expression** `m_cWhiteRockLoginResult.LoadString( strReceive )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L149) **if_statement** `if( !m_cWhiteRockLoginResult.LoadString( strReceive ) )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L149) **return_statement** `return nResult;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L149) **unary_expression** `!m_cWhiteRockLoginResult.LoadString( strReceive )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L157) **assignment_expression** `strResult = m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L157) **call_expression** `m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L158) **assignment_expression** `strUUID = m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L158) **call_expression** `m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L159) **assignment_expression** `strUserNum = m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L159) **call_expression** `m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L161) **binary_expression** `_ttoi(strResult) != HTTP_STATUS_OK`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L161) **call_expression** `_ttoi(strResult)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L161) **if_statement** `if ( _ttoi(strResult) != HTTP_STATUS_OK)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L163) **call_expression** `CConsoleMessage::GetInstance()`
- [L163–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L163-L165) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), strResult, strUserID)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L164) **call_expression** `_T("<string>")`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L167) **assignment_expression** `nResult = _ttoi(strResult)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L167) **call_expression** `_ttoi(strResult)`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L169) **return_statement** `return nResult;`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L172) **call_expression** `SetUUID( strUUID )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L175) **call_expression** `_ttoi(strUserNum)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L175) **init_declarator** `nTemp = _ttoi(strUserNum)`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L176) **call_expression** `SetUserNum( nTemp )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L178) **assignment_expression** `nResult = _ttoi(strResult)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L178) **call_expression** `_ttoi(strResult)`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L180) **return_statement** `return nResult;`

### CWhiteRock::SendLogoutXML — [L183–218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L183-L218)

`bool CWhiteRock::SendLogoutXML( const TCHAR* strUserUUID )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L185) **call_expression** `init()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L191) **init_declarator** `strPath = "<string>"`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L193) **assignment_expression** `UserUUID = strUserUUID`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L195) **call_expression** `SetUserUUID( "<string>", UserUUID )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L197) **assignment_expression** `strLogoutXML = "<string>"`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L198) **assignment_expression** `strLogoutXML += m_cWhiteRockLogout.GetXmlString()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L198) **call_expression** `m_cWhiteRockLogout.GetXmlString()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L200) **call_expression** `m_cHttpPatch.SendData( strPath, strLogoutXML, strReceive )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L200) **if_statement** `if( !m_cHttpPatch.SendData( strPath, strLogoutXML, strReceive ) )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L200) **return_statement** `return false;`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L200) **unary_expression** `!m_cHttpPatch.SendData( strPath, strLogoutXML, strReceive )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L202) **call_expression** `m_cWhiteRockLogoutResult.LoadString( strReceive )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L202) **if_statement** `if( !m_cWhiteRockLogoutResult.LoadString( strReceive ) )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L202) **return_statement** `return false;`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L202) **unary_expression** `!m_cWhiteRockLogoutResult.LoadString( strReceive )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L206) **assignment_expression** `strResult = m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L206) **call_expression** `m_cWhiteRockLoginResult.GetData( "<string>" )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L208) **binary_expression** `_ttoi(strResult) != HTTP_STATUS_OK`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L208) **call_expression** `_ttoi(strResult)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L208) **if_statement** `if ( _ttoi(strResult) != HTTP_STATUS_OK)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L210) **call_expression** `CConsoleMessage::GetInstance()`
- [L210–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L210-L212) **call_expression** `CConsoleMessage::GetInstance()->Write( _T("<string>"), strUserUUID)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L211) **call_expression** `_T("<string>")`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L214) **return_statement** `return false;`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L217) **return_statement** `return true;`

## Global, member initializer and inline expression evidence
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L5) **init_declarator** `* CWhiteRock::SelfInstance = NULL`

## Call-name cross-reference candidates
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L157), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L158), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L159), [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L206)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L163), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L210)
- [`GetXmlString`](../../symbols/7c.md#sym-7ce761b2add7b3dcf7c4b8f82edc6b56b1f7af49): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L145), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L198)
- [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L149), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L202)
- [`LoadXml`](../../symbols/e6.md#sym-e6ca2d0c1778ff13a90472102aa72ea68231e775): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L40), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L42)
- [`SendData`](../../symbols/6a.md#sym-6ae3d76635426c592759e8986c1eb36de27d7c8d): [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L147), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L200)
- [`SetData`](../../symbols/6a.md#sym-6a82d43ca75ef70c93a1820be4b687a728b8bdbd): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L50), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L56), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L62), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L68)
- [`SetPort`](../../symbols/c9.md#sym-c9335c05fbd2cf78f5ccf7b825fa529c40068886): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L78)
- [`SetServer`](../../symbols/ad.md#sym-ad4bb5c69f515aa444f353960a644a1af0b27b2b): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L77)
- [`SetUUID`](../../symbols/63.md#sym-63fd500e14543efe6f5eac85a82c1be70f5882aa): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L172)
- [`SetUserID`](../../symbols/22.md#sym-226455f042820f9df638ee8f9f4dbd9925cd7926): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L140)
- [`SetUserIP`](../../symbols/c3.md#sym-c3190f5a329c3f2e8fa5bb985222736a2670ee7d): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L142)
- [`SetUserNum`](../../symbols/f0.md#sym-f06728d043366cf4899073df8ff8e44a623e717e): [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L176)
- [`SetUserPass`](../../symbols/2a.md#sym-2ac1e1b9fea9b5385e6ffdc0116a2f744ddc6064): [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L141)
- [`SetUserUUID`](../../symbols/1e.md#sym-1ea8f253f74e47095cda59b0ba0787da19e896c4): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L195)
- [`Write`](../../symbols/4a.md#sym-4a48932789d199bbed709777e2d743ca2bafdc6c): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L163), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L210)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L164), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L211)
- [`_ttoi`](../../symbols/05.md#sym-05ae6b287d2993c6488811f4776b031daf891621): [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L161), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L167), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L175), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L178), [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L208)
- [`init`](../../symbols/fd.md#sym-fd62812fbd9ec4c7f99aa4f6253fead2388eb238): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L123), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L185)

## Lexical fallback (review macro or parser coverage)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L15) `CWhiteRock* CWhiteRock::GetInstance()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L72) `void CWhiteRock::SetWhiteRockInfo( const TCHAR* szWRName, int nWRPort )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L121) `int CWhiteRock::SendLoginXML( const TCHAR* strUserID, const TCHAR* strUserPass, const TCHAR* strUserIP )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_CWhiteRock.cpp#L183) `bool CWhiteRock::SendLogoutXML( const TCHAR* strUserUUID )`
