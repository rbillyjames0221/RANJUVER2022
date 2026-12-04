# RanSource/Lib_Network/gamecode.cpp

Source: [RanSource/Lib_Network/gamecode.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp)

- Encoding: `utf-8-sig`; lines: 274
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/Lib_Network/Lib_Network.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/Lib_Network.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Network/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L2) `gamecode.h` — relative-exact: [RanSource/Lib_Network/gamecode.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L6) `#endif`

## Function list
- [L15–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L15-L27) `CGameClient::CGameClient()` → [`CGameClient`](../../symbols/a6.md#sym-a63b447ede398f7370a07fa04b3b217215b31c1b)
- [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L28-L32) `CGameClient::~CGameClient()` → [`~CGameClient`](../../symbols/86.md#sym-861457dbf81585530c4c30084a660d78cd664a11)
- [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L34-L37) `void CGameClient::create_a0()` → [`create_a0`](../../symbols/88.md#sym-8830ceba36b13e39125641c84e54d6b965cb259d)
- [L39–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L39-L52) `void CGameClient::encrypt_a0_with_PublicKey_Key0()` → [`encrypt_a0_with_PublicKey_Key0`](../../symbols/76.md#sym-7602ce06aa5374af818ef8117253f9b6ad9c9caa)
- [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L54-L58) `short CGameClient::get_a0( unsigned char* pData )` → [`get_a0`](../../symbols/46.md#sym-46b8590412aa5dca0368207cdb8b549f34edf02a)
- [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L67-L70) `void CGameClient::set_c0( unsigned char* pData )` → [`set_c0`](../../symbols/60.md#sym-6094f1ce8f2d6cedbafe527232685c2e6e1e32dc)
- [L79–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L79-L86) `void CGameClient::decrypt_c0_with_PublicKey_Key0()` → [`decrypt_c0_with_PublicKey_Key0`](../../symbols/ec.md#sym-ecc411201414d64311570c941c4e9072091218c5)
- [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L87-L90) `void CGameClient::create_PrivateKey_Key1_with_c0()` → [`create_PrivateKey_Key1_with_c0`](../../symbols/07.md#sym-073efd0096e25b7305878e76cdd21b0edcd98ac3)
- [L91–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L91-L104) `void CGameClient::encrypt_data_with_PrivateKey_Key1( const char *pbuf, int nLen )` → [`encrypt_data_with_PrivateKey_Key1`](../../symbols/09.md#sym-09ab9b5e9d63e3f02b4864b2c462f084a942002f)
- [L106–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L106-L112) `void CGameClient::get_data( unsigned char* pData )` → [`get_data`](../../symbols/4f.md#sym-4f607077f610fe4804d0ce329d1b3377ad20b579)
- [L128–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L128-L140) `int CGameClient::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )` → [`decrypt_data_with_PrivateKey_Key1`](../../symbols/4f.md#sym-4f44180a559ea5b9599bc33b1382090571310088)
- [L145–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L145-L157) `CGameServer::CGameServer()` → [`CGameServer`](../../symbols/07.md#sym-0790f0ec676d33f206d1d7d3c902be1dc8c573ea)
- [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L158-L162) `CGameServer::~CGameServer()` → [`~CGameServer`](../../symbols/c6.md#sym-c6b2a3ea3531fb638bc539b2b920ce5eeaaf2dbf)
- [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L164-L167) `void CGameServer::create_c0()` → [`create_c0`](../../symbols/16.md#sym-1684134425c1df4ea42ff425c6077a01f4d9e5ba)
- [L169–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L169-L184) `void CGameServer::encrypt_c0_with_PublicKey_Key0()` → [`encrypt_c0_with_PublicKey_Key0`](../../symbols/90.md#sym-90332636222448c8c2a720ed3b9ff783ec26001b)
- [L186–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L186-L190) `short CGameServer::get_c0( unsigned char* pData )` → [`get_c0`](../../symbols/83.md#sym-836335dfba1557f1bcdc9b3a9b6b365f52cdd796)
- [L199–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L199-L202) `void CGameServer::set_a0( unsigned char* pData )` → [`set_a0`](../../symbols/ee.md#sym-ee7b7b5644b65b1c34b1e10ee2216a3628f824a9)
- [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L211-L223) `void CGameServer::decrypt_a0_with_PublicKey_Key0()` → [`decrypt_a0_with_PublicKey_Key0`](../../symbols/b9.md#sym-b9832a039428bc2ea1f35ac20a9338d111b187c9)
- [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L225-L228) `void CGameServer::create_PrivateKey_Key1_with_a0()` → [`create_PrivateKey_Key1_with_a0`](../../symbols/20.md#sym-2005494faa07edf307539937059a31c9b90cbdb2)
- [L230–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L230-L243) `void CGameServer::encrypt_data_with_PrivateKey_Key1( const char * pbuf, int nLen )` → [`encrypt_data_with_PrivateKey_Key1`](../../symbols/09.md#sym-09ab9b5e9d63e3f02b4864b2c462f084a942002f)
- [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L250-L253) `void CGameServer::set_data( unsigned char* pData )` → [`set_data`](../../symbols/11.md#sym-1132c89c4b6daa9edbf6ad38b53788f2c0f49047)
- [L262–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L262-L274) `int CGameServer::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )` → [`decrypt_data_with_PrivateKey_Key1`](../../symbols/4f.md#sym-4f44180a559ea5b9599bc33b1382090571310088)

### CGameClient::CGameClient — [L15–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L15-L27)

`CGameClient::CGameClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L17) **assignment_expression** `m_pdhkey = new CDHKey(64)`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L17) **new_expression** `new CDHKey(64)`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L18) **assignment_expression** `m_pstPacket = (NetPacket_St *) m_client_buf`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L18) **cast_expression** `(NetPacket_St *) m_client_buf`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L19) **assignment_expression** `m_pstData = (NetData_St *) m_pstPacket->uszData`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L19) **cast_expression** `(NetData_St *) m_pstPacket->uszData`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L20) **call_expression** `memset( m_key_a0, 0, sizeof(m_key_a0) )`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L20) **sizeof_expression** `sizeof(m_key_a0)`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L21) **call_expression** `memset( m_key_c0, 0, sizeof(m_key_c0) )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L21) **sizeof_expression** `sizeof(m_key_c0)`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L22) **binary_expression** `i<8`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L22) **for_statement** `for ( int i=0; i<8; i++ )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L22) **init_declarator** `i=0`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L22) **update_expression** `i++`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L23) **assignment_expression** `m_PublicKey_Key0[i] = i`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L24) **call_expression** `memset( m_PrivateKey_Key1, <number>, sizeof(m_PrivateKey_Key1) )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L24) **sizeof_expression** `sizeof(m_PrivateKey_Key1)`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L25) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L25) **sizeof_expression** `sizeof(m_iv)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L26) **call_expression** `srand( (unsigned) time(NULL) )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L26) **call_expression** `time(NULL)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L26) **cast_expression** `(unsigned) time(NULL)`

### CGameClient::~CGameClient — [L28–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L28-L32)

`CGameClient::~CGameClient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L30) **binary_expression** `m_pdhkey != NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L30) **if_statement** `if ( m_pdhkey != NULL )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L31) **delete_expression** `delete m_pdhkey`

### CGameClient::create_a0 — [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L34-L37)

`void CGameClient::create_a0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L36) **call_expression** `m_pdhkey->CreateKeyPair( m_key_a0 )`

### CGameClient::encrypt_a0_with_PublicKey_Key0 — [L39–52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L39-L52)

`void CGameClient::encrypt_a0_with_PublicKey_Key0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L41) **assignment_expression** `m_pstData->uszRandNum = (unsigned char)rand()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L41) **call_expression** `rand()`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L41) **cast_expression** `(unsigned char)rand()`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L42) **call_expression** `memcpy( m_pstData->uszData, m_key_a0, sizeof(m_key_a0) )`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L42) **sizeof_expression** `sizeof(m_key_a0)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L45) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L45) **sizeof_expression** `sizeof(m_iv)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L46) **cast_expression** `(unsigned char *)m_pstData`
- [L46–48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L46-L48) **call_expression** `m_cfbdes.encrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData , sizeof(m_pstData->uszRandNum) + sizeof(m_key_a0) , m_PublicKey_Key0, m_iv )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L47) **binary_expression** `sizeof(m_pstData->uszRandNum) + sizeof(m_key_a0)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L47) **sizeof_expression** `sizeof(m_key_a0)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L47) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **assignment_expression** `m_pstPacket->sPacketSize = sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + sizeof(m_key_a0)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + sizeof(m_key_a0)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **sizeof_expression** `sizeof(m_key_a0)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L51) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`

### CGameClient::get_a0 — [L54–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L54-L58)

`short CGameClient::get_a0( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L56) **call_expression** `memcpy( pData, m_pstPacket, m_pstPacket->sPacketSize )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L57) **return_statement** `return m_pstPacket->sPacketSize;`

### CGameClient::set_c0 — [L67–70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L67-L70)

`void CGameClient::set_c0( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L69) **call_expression** `memcpy( m_client_buf, pData, Net_Packet_Max_Size )`

### CGameClient::decrypt_c0_with_PublicKey_Key0 — [L79–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L79-L86)

`void CGameClient::decrypt_c0_with_PublicKey_Key0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L82) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L82) **sizeof_expression** `sizeof(m_iv)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L83) **call_expression** `m_cfbdes.decrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData, m_pstPacket->sPacketSize, m_PublicKey_Key0, m_iv )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L83) **cast_expression** `(unsigned char *)m_pstData`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L85) **call_expression** `memcpy( m_key_c0, m_pstData->uszData, sizeof(m_key_c0) )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L85) **sizeof_expression** `sizeof(m_key_c0)`

### CGameClient::create_PrivateKey_Key1_with_c0 — [L87–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L87-L90)

`void CGameClient::create_PrivateKey_Key1_with_c0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L89) **call_expression** `m_pdhkey->Agree( m_PrivateKey_Key1, m_key_c0 )`

### CGameClient::encrypt_data_with_PrivateKey_Key1 — [L91–104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L91-L104)

`void CGameClient::encrypt_data_with_PrivateKey_Key1( const char *pbuf, int nLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L93) **assignment_expression** `m_pstData->uszRandNum = (unsigned char )rand()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L93) **call_expression** `rand()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L93) **cast_expression** `(unsigned char )rand()`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L94) **call_expression** `memcpy( m_pstData->uszData, pbuf, nLen )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L97) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L97) **sizeof_expression** `sizeof(m_iv)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L98) **cast_expression** `(unsigned char *)m_pstData`
- [L98–100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L98-L100) **call_expression** `m_cfbdes.encrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData , sizeof(m_pstData->uszRandNum) + nLen , m_PrivateKey_Key1, m_iv )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L99) **binary_expression** `sizeof(m_pstData->uszRandNum) + nLen`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L99) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L103) **assignment_expression** `m_pstPacket->sPacketSize = sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + nLen`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L103) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L103) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + nLen`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L103) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L103) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`

### CGameClient::get_data — [L106–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L106-L112)

`void CGameClient::get_data( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L108–111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L108-L111) **call_expression** `memcpy( pData, m_pstPacket, m_pstPacket->sPacketSize )`

### CGameClient::decrypt_data_with_PrivateKey_Key1 — [L128–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L128-L140)

`int CGameClient::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L131) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L131) **sizeof_expression** `sizeof(m_iv)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L132) **call_expression** `m_cfbdes.decrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData, m_pstPacket->sPacketSize, m_PrivateKey_Key1, m_iv )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L132) **cast_expression** `(unsigned char *)m_pstData`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L134) **binary_expression** `m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L134) **binary_expression** `m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize) - sizeof(m_pstData->uszRandNum)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L134) **init_declarator** `nRecvLen = m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize) - sizeof(m_pstData->uszRandNum)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L134) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L134) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L135) **binary_expression** `nRecvLen > nLen`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L135) **if_statement** `if ( nRecvLen > nLen )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L136) **return_statement** `return -1;`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L138) **call_expression** `memcpy( pbuf, m_pstData->uszData, nRecvLen )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L139) **return_statement** `return nRecvLen;`

### CGameServer::CGameServer — [L145–157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L145-L157)

`CGameServer::CGameServer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L147) **assignment_expression** `m_pdhkey = new CDHKey(64)`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L147) **new_expression** `new CDHKey(64)`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L148) **assignment_expression** `m_pstPacket = (NetPacket_St *)m_server_buf`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L148) **cast_expression** `(NetPacket_St *)m_server_buf`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L149) **assignment_expression** `m_pstData = (NetData_St *)m_pstPacket->uszData`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L149) **cast_expression** `(NetData_St *)m_pstPacket->uszData`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L150) **call_expression** `memset( m_key_a0, 0, sizeof(m_key_a0) )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L150) **sizeof_expression** `sizeof(m_key_a0)`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L151) **call_expression** `memset( m_key_c0, 0, sizeof(m_key_c0) )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L151) **sizeof_expression** `sizeof(m_key_c0)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L152) **binary_expression** `i<8`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L152) **for_statement** `for ( int i=0; i<8; i++ )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L152) **init_declarator** `i=0`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L152) **update_expression** `i++`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L153) **assignment_expression** `m_PublicKey_Key0[i] = i`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L154) **call_expression** `memset( m_PrivateKey_Key1, <number>, <number> )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L155) **call_expression** `memset( m_iv, 0, 8 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L156) **call_expression** `srand( (unsigned)time(NULL) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L156) **call_expression** `time(NULL)`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L156) **cast_expression** `(unsigned)time(NULL)`

### CGameServer::~CGameServer — [L158–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L158-L162)

`CGameServer::~CGameServer()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L160) **binary_expression** `m_pdhkey != NULL`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L160) **if_statement** `if ( m_pdhkey != NULL )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L161) **delete_expression** `delete m_pdhkey`

### CGameServer::create_c0 — [L164–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L164-L167)

`void CGameServer::create_c0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L166) **call_expression** `m_pdhkey->CreateKeyPair( m_key_c0 )`

### CGameServer::encrypt_c0_with_PublicKey_Key0 — [L169–184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L169-L184)

`void CGameServer::encrypt_c0_with_PublicKey_Key0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L171) **assignment_expression** `m_pstData->uszRandNum = (unsigned char) rand()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L171) **call_expression** `rand()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L171) **cast_expression** `(unsigned char) rand()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L172) **call_expression** `memcpy( m_pstData->uszData, m_key_c0, sizeof(m_key_c0) )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L172) **sizeof_expression** `sizeof(m_key_c0)`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L175) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L175) **sizeof_expression** `sizeof(m_iv)`
- [L176–181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L176-L181) **call_expression** `m_cfbdes.encrypt( (unsigned char *) m_pstData, (unsigned char *) m_pstData, sizeof(m_pstData->uszRandNum) + sizeof(m_key_c0), m_PublicKey_Key0, m_iv )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L177) **cast_expression** `(unsigned char *) m_pstData`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L178) **cast_expression** `(unsigned char *) m_pstData`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L179) **binary_expression** `sizeof(m_pstData->uszRandNum) + sizeof(m_key_c0)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L179) **sizeof_expression** `sizeof(m_key_c0)`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L179) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **assignment_expression** `m_pstPacket->sPacketSize = sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + sizeof(m_key_c0)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + sizeof(m_key_c0)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **sizeof_expression** `sizeof(m_key_c0)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L183) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`

### CGameServer::get_c0 — [L186–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L186-L190)

`short CGameServer::get_c0( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L188) **call_expression** `memcpy( pData, m_pstPacket, m_pstPacket->sPacketSize )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L189) **return_statement** `return m_pstPacket->sPacketSize;`

### CGameServer::set_a0 — [L199–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L199-L202)

`void CGameServer::set_a0( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L201) **call_expression** `memcpy( m_server_buf, pData, Net_Packet_Max_Size )`

### CGameServer::decrypt_a0_with_PublicKey_Key0 — [L211–223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L211-L223)

`void CGameServer::decrypt_a0_with_PublicKey_Key0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L214) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L214) **sizeof_expression** `sizeof(m_iv)`
- [L215–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L215-L220) **call_expression** `m_cfbdes.decrypt( (unsigned char *) m_pstData, (unsigned char *) m_pstData, m_pstPacket->sPacketSize, m_PublicKey_Key0, m_iv )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L216) **cast_expression** `(unsigned char *) m_pstData`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L217) **cast_expression** `(unsigned char *) m_pstData`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L222) **call_expression** `memcpy( m_key_a0, m_pstData->uszData, sizeof(m_key_a0) )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L222) **sizeof_expression** `sizeof(m_key_a0)`

### CGameServer::create_PrivateKey_Key1_with_a0 — [L225–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L225-L228)

`void CGameServer::create_PrivateKey_Key1_with_a0()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L227) **call_expression** `m_pdhkey->Agree( m_PrivateKey_Key1, m_key_a0 )`

### CGameServer::encrypt_data_with_PrivateKey_Key1 — [L230–243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L230-L243)

`void CGameServer::encrypt_data_with_PrivateKey_Key1( const char * pbuf, int nLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L232) **assignment_expression** `m_pstData->uszRandNum = (unsigned char )rand()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L232) **call_expression** `rand()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L232) **cast_expression** `(unsigned char )rand()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L233) **call_expression** `memcpy( m_pstData->uszData, pbuf, nLen )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L236) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L236) **sizeof_expression** `sizeof(m_iv)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L237) **cast_expression** `(unsigned char *)m_pstData`
- [L237–239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L237-L239) **call_expression** `m_cfbdes.encrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData , sizeof(m_pstData->uszRandNum) + nLen , m_PrivateKey_Key1, m_iv )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L238) **binary_expression** `sizeof(m_pstData->uszRandNum) + nLen`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L238) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L242) **assignment_expression** `m_pstPacket->sPacketSize = sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + nLen`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L242) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L242) **binary_expression** `sizeof(m_pstPacket->sPacketSize) + sizeof(m_pstData->uszRandNum) + nLen`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L242) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L242) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`

### CGameServer::set_data — [L250–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L250-L253)

`void CGameServer::set_data( unsigned char* pData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L252) **call_expression** `memcpy( m_server_buf, pData, Net_Packet_Max_Size )`

### CGameServer::decrypt_data_with_PrivateKey_Key1 — [L262–274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L262-L274)

`int CGameServer::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L265) **call_expression** `memset( m_iv, 0, sizeof(m_iv) )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L265) **sizeof_expression** `sizeof(m_iv)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L266) **call_expression** `m_cfbdes.decrypt( (unsigned char *)m_pstData, (unsigned char *)m_pstData, m_pstPacket->sPacketSize, m_PrivateKey_Key1, m_iv )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L266) **cast_expression** `(unsigned char *)m_pstData`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L268) **binary_expression** `m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L268) **binary_expression** `m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize) - sizeof(m_pstData->uszRandNum)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L268) **init_declarator** `nRecvLen = m_pstPacket->sPacketSize - sizeof(m_pstPacket->sPacketSize) - sizeof(m_pstData->uszRandNum)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L268) **sizeof_expression** `sizeof(m_pstData->uszRandNum)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L268) **sizeof_expression** `sizeof(m_pstPacket->sPacketSize)`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L269) **binary_expression** `nRecvLen > nLen`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L269) **if_statement** `if ( nRecvLen > nLen )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L270) **return_statement** `return -1;`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L272) **call_expression** `memcpy( pbuf, m_pstData->uszData, nRecvLen )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L273) **return_statement** `return nRecvLen;`

## Call-name cross-reference candidates
- [`Agree`](../../symbols/ee.md#sym-ee68d3496bb455d50d1b8a9987c710dd56818065): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L89), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L227)
- [`CreateKeyPair`](../../symbols/e3.md#sym-e30a24707b5f7150e316ab9cbf6f5bd4ed8a5d7d): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L36), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L166)
- [`decrypt`](../../symbols/e7.md#sym-e7e371f3f8aa56895e9ad4790a53432f2dbca362): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L83), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L132), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L215), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L266)
- [`encrypt`](../../symbols/dc.md#sym-dc65dfc08b64ac13cf3fcb3e954576bcc619061e): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L46), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L98), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L176), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L237)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L42), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L56), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L69), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L85), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L94), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L108), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L138), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L172), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L188), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L201), [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L222), [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L233), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L252), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L272)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L20), [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L21), [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L24), [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L25), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L45), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L82), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L97), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L131), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L150), [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L151), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L154), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L155), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L175), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L214), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L236), [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L265)
- [`rand`](../../symbols/52.md#sym-524005606ce5a9dca230b8d334e82c37526bd9a5): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L41), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L93), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L171), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L232)
- [`srand`](../../symbols/51.md#sym-51480679cc628618e1f82224a11a2de1db4a36e5): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L26), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L156)
- [`time`](../../symbols/71.md#sym-714eea0f4c980736bde0065fe73f573487f08e3a): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L26), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L156)

## Lexical fallback (review macro or parser coverage)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L54) `short CGameClient::get_a0( unsigned char* pData )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L67) `void CGameClient::set_c0( unsigned char* pData )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L91) `void CGameClient::encrypt_data_with_PrivateKey_Key1( const char *pbuf, int nLen )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L106) `void CGameClient::get_data( unsigned char* pData )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L128) `int CGameClient::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L186) `short CGameServer::get_c0( unsigned char* pData )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L199) `void CGameServer::set_a0( unsigned char* pData )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L230) `void CGameServer::encrypt_data_with_PrivateKey_Key1( const char * pbuf, int nLen )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L250) `void CGameServer::set_data( unsigned char* pData )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/gamecode.cpp#L262) `int CGameServer::decrypt_data_with_PrivateKey_Key1( char * pbuf, int nLen )`
