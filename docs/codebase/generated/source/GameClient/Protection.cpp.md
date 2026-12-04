# RanSource/GameClient/Protection.cpp

Source: [RanSource/GameClient/Protection.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp)

- Encoding: `cp949`; lines: 154
- Parsed function definitions: 8; syntax errors: 6
- Project membership: [RanSource/GameClient/GameClient.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/GameClient.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameClient/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L2) `.\Protection.h` — relative-exact: [RanSource/GameClient/Protection.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.h)

## Function list
- [L7–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L7-L17) `CProtection::CProtection(void)` → [`CProtection`](../../symbols/83.md#sym-837e17ff4dd7519fb4c729a8eef626d9af1cef4c)
- [L19–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L19-L22) `CProtection::~CProtection(void)` → [`~CProtection`](../../symbols/c7.md#sym-c7010f7b70b235435080a0c2b1a84a7f52ac2341)
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L25-L28) `void CProtection::Init()` → [`Init`](../../symbols/19.md#sym-19682bdb9185a5fa9d763d414d0443d3a0bc2456)
- [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L31-L35) `CProtection& CProtection::GetInstance()` → [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9)
- [L37–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L37-L83) `void CProtection::RegistryRecord()` → [`RegistryRecord`](../../symbols/97.md#sym-97714a8269375c00ddf5eb2a2af7c6089ea9dbc3)
- [L85–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L85-L107) `void CProtection::RegistryDelete()` → [`RegistryDelete`](../../symbols/70.md#sym-7066c141f2691e1d0bc1b41fc4ca4ee7239856f3)
- [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L109-L122) `BOOL CProtection::Pesudo_IsDebuggerPresent()` → [`Pesudo_IsDebuggerPresent`](../../symbols/e7.md#sym-e79144661a64f890946f1b0d9a6be62309332afe)
- [L124–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L124-L154) `void CProtection::WindowsSyStemCompulsoryDown()` → [`WindowsSyStemCompulsoryDown`](../../symbols/c1.md#sym-c1857dfdab1ed8c130c2cdc4dccdadbf4c0e134e)

### CProtection::CProtection — [L7–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L7-L17)

`CProtection::CProtection(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L9) **call_expression** `SecureZeroMemory(&hKey, sizeof(HKEY))`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L9) **sizeof_expression** `sizeof(HKEY)`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L10) **call_expression** `SecureZeroMemory(&dwData, sizeof(DWORD))`
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L10) **sizeof_expression** `sizeof(DWORD)`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L11) **call_expression** `SecureZeroMemory(&lRet, sizeof(LONG))`
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L11) **sizeof_expression** `sizeof(LONG)`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L12) **call_expression** `SecureZeroMemory(&lpValueName,sizeof(LPCSTR))`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L12) **sizeof_expression** `sizeof(LPCSTR)`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L13) **call_expression** `SecureZeroMemory(&CONTEXTDebug, sizeof(CONTEXT))`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L13) **sizeof_expression** `sizeof(CONTEXT)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L14) **call_expression** `SecureZeroMemory(&DR_7, sizeof(DebugReg7*))`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L14) **sizeof_expression** `sizeof(DebugReg7*)`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L16) **assignment_expression** `CONTEXTDebug.ContextFlags = CONTEXT_DEBUG_REGISTERS`

### CProtection::~CProtection — [L19–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L19-L22)

`CProtection::~CProtection(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L21) **call_expression** `RegistryDelete()`

### CProtection::Init — [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L25-L28)

`void CProtection::Init()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L27) **call_expression** `RegistryRecord()`

### CProtection::GetInstance — [L31–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L31-L35)

`CProtection& CProtection::GetInstance()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L34) **return_statement** `return preservationObj;`

### CProtection::RegistryRecord — [L37–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L37-L83)

`void CProtection::RegistryRecord()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L39) **assignment_expression** `lRet = RegCreateKey(HKEY_LOCAL_MACHINE, "<string>", &hKey)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L39) **call_expression** `RegCreateKey(HKEY_LOCAL_MACHINE, "<string>", &hKey)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L40) **binary_expression** `lRet != ERROR_SUCCESS`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L40) **if_statement** `if( lRet != ERROR_SUCCESS )//실패`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L43) **call_expression** `CProtection::WindowsSyStemCompulsoryDown()`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L48-L49) **assignment_expression** `lRet = RegSetValueEx(hKey, lpValueName, 0, REG_DWORD, (LPBYTE) &dwData, sizeof(DWORD))`
- [L48–49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L48-L49) **call_expression** `RegSetValueEx(hKey, lpValueName, 0, REG_DWORD, (LPBYTE) &dwData, sizeof(DWORD))`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L49) **binary_expression** `(LPBYTE) &dwData`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L49) **sizeof_expression** `sizeof(DWORD)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L50) **binary_expression** `lRet != ERROR_SUCCESS`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L50) **if_statement** `if( lRet != ERROR_SUCCESS )//실패`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L53) **call_expression** `CProtection::WindowsSyStemCompulsoryDown()`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L60) **call_expression** `RegCloseKey(hKey)`

### CProtection::RegistryDelete — [L85–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L85-L107)

`void CProtection::RegistryDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L87) **assignment_expression** `lRet = RegOpenKeyEx(HKEY_LOCAL_MACHINE, "<string>", 0, KEY_ALL_ACCESS, &hKey)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L87) **call_expression** `RegOpenKeyEx(HKEY_LOCAL_MACHINE, "<string>", 0, KEY_ALL_ACCESS, &hKey)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L88) **binary_expression** `lRet != ERROR_SUCCESS`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L88) **if_statement** `if ( lRet != ERROR_SUCCESS )//실패`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L96) **assignment_expression** `lRet = RegDeleteValue(HKEY_LOCAL_MACHINE, lpValueName)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L96) **call_expression** `RegDeleteValue(HKEY_LOCAL_MACHINE, lpValueName)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L97) **binary_expression** `lRet != ERROR_SUCCESS`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L97) **if_statement** `if ( lRet != ERROR_SUCCESS)//실패`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L106) **call_expression** `RegCloseKey(hKey)`

### CProtection::Pesudo_IsDebuggerPresent — [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L109-L122)

`BOOL CProtection::Pesudo_IsDebuggerPresent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L111) **init_declarator** `Retval = 0`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L116) **binary_expression** `eax+0x30`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L117) **binary_expression** `eax+0x2`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L121) **return_statement** `return Retval;`

### CProtection::WindowsSyStemCompulsoryDown — [L124–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L124-L154)

`void CProtection::WindowsSyStemCompulsoryDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Call-name cross-reference candidates
- [`RegCloseKey`](../../symbols/5f.md#sym-5f391837b0b1b6f174091f88fc7d09fa7a9c15a1): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L60), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L106)
- [`RegCreateKey`](../../symbols/9a.md#sym-9af4da9c55a72562dcd8b0b7da3ed6563216926f): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L39)
- [`RegDeleteValue`](../../symbols/61.md#sym-619b8440c62c15b23942229cc34f2c4f561fd86d): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L96)
- [`RegOpenKeyEx`](../../symbols/59.md#sym-59215bacbba5ea63cb179fe563df16961ae410d9): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L87)
- [`RegSetValueEx`](../../symbols/27.md#sym-27c8d08d21b22d3fea8c4588ede928fdcf8a2be7): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L48)
- [`RegistryDelete`](../../symbols/70.md#sym-7066c141f2691e1d0bc1b41fc4ca4ee7239856f3): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L21)
- [`RegistryRecord`](../../symbols/97.md#sym-97714a8269375c00ddf5eb2a2af7c6089ea9dbc3): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L27)
- [`SecureZeroMemory`](../../symbols/ab.md#sym-abde6995c7abb49ad072c8e4659289dbf7dfabb9): [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L9), [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L10), [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L11), [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L12), [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L13), [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L14)
- [`WindowsSyStemCompulsoryDown`](../../symbols/c1.md#sym-c1857dfdab1ed8c130c2cdc4dccdadbf4c0e134e): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L43), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L53)

## Lexical fallback (review macro or parser coverage)
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L45) `else`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L55) `else`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L93) `else`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L101) `else`

## Parser issue locations
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L112) ERROR
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L115) ERROR
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L115) ERROR
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L116) ERROR
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L117) ERROR
- [L118–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameClient/Protection.cpp#L118-L119) ERROR
