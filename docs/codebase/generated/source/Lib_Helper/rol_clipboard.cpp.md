# RanSource/Lib_Helper/rol_clipboard.cpp

Source: [RanSource/Lib_Helper/rol_clipboard.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp)

- Encoding: `cp949`; lines: 181
- Parsed function definitions: 10; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L2) `strstream` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L3) `rol_clipboard.h` — relative-exact: [RanSource/Lib_Helper/rol_clipboard.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L12) **enumerator** `ROL_SIZE = 256`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L13) **declaration** `const char ROL_NAME[] = "<string>";`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L14) **declaration** `UINT uROLFORMAT = (UINT)(-1);`
- [L16–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L16-L29) **struct_specifier** `SROL_HEADER`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L18) **field_declaration** `__time64_t tLANCH;`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L19) **field_declaration** `char szBUFFER[ROL_SIZE-sizeof(__time64_t)];`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L8) `#endif`

## Function list
- [L21–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L21-L28) `SROL_HEADER()` → [`SROL_HEADER`](../../symbols/d0.md#sym-d0c790d9f90588e18a2ed97d961432ec1ab52e2d)
- [L31–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L31-L43) `void _showLastError ( LPSTR lpszFunction )` → [`_showLastError`](../../symbols/56.md#sym-56caae28d700f7fc84de20246d4eb21404089ac5)
- [L45–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L45-L65) `HGLOBAL NewGlobalAlloc ()` → [`NewGlobalAlloc`](../../symbols/63.md#sym-63e487d4e636d23ba25e3c075af35233c2cecd49)
- [L67–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L67-L72) `void ClearGlobalAlloc ( HANDLE hROL )` → [`ClearGlobalAlloc`](../../symbols/d7.md#sym-d74630e51b51f09156e6fa2021d764e05b29bab7)
- [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L74-L80) `void EmptyClipboard ()` → [`EmptyClipboard`](../../symbols/6b.md#sym-6b935bfcf45b92445936931220051cb819c2fc5b)
- [L82–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L82-L92) `bool InitClipboard ()` → [`InitClipboard`](../../symbols/0f.md#sym-0f0e970b7028aa9c916107fb2598b81bd9b3af48)
- [L94–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L94-L124) `HANDLE PutClipboard ( HWND hwnd )` → [`PutClipboard`](../../symbols/a9.md#sym-a9138a63655543109e4044b001579c051157ffc1)
- [L126–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L126-L145) `HANDLE GetClipboard ( HWND hwnd )` → [`GetClipboard`](../../symbols/1f.md#sym-1f45e03a203949e68c45bdc605f4acfd96b9a475)
- [L147–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L147-L166) `bool CheckClipboard ( HANDLE hROL )` → [`CheckClipboard`](../../symbols/05.md#sym-05b6d9df063c53052a524e14f9f683838c910146)
- [L168–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L168-L180) `bool RolHeadCheck ( HWND hwnd )` → [`RolHeadCheck`](../../symbols/a4.md#sym-a4d6f28dbb6cdc271e692eff129e647b16face4b)

### SROL_HEADER — [L21–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L21-L28)

`SROL_HEADER()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L23) **call_expression** `CTime::GetCurrentTime()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L23) **init_declarator** `cCUR = CTime::GetCurrentTime()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L24) **assignment_expression** `tLANCH = cCUR.GetTime()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L24) **call_expression** `cCUR.GetTime()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L26) **binary_expression** `ROL_SIZE-sizeof(__time64_t)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L26) **call_expression** `memset ( szBUFFER, 0, ROL_SIZE-sizeof(__time64_t) )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L26) **sizeof_expression** `sizeof(__time64_t)`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L27) **call_expression** `memcpy ( szBUFFER, ROL_NAME, strlen(ROL_NAME) )`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L27) **call_expression** `strlen(ROL_NAME)`

### _showLastError — [L31–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L31-L43)

`void _showLastError ( LPSTR lpszFunction )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L33) **call_expression** `GetLastError()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L33) **init_declarator** `dwERR = GetLastError()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L35) **init_declarator** `szError[128] = {0}`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L36) **call_expression** `_snprintf( szError, 128, "<string>", lpszFunction, dwERR )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L41) **call_expression** `MessageBox ( NULL, szError, "<string>", MB_OK )`

### NewGlobalAlloc — [L45–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L45-L65)

`HGLOBAL NewGlobalAlloc ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L47) **binary_expression** `GMEM_ZEROINIT\|GMEM_MOVEABLE`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L47) **call_expression** `::GlobalAlloc ( GMEM_ZEROINIT\|GMEM_MOVEABLE, ROL_SIZE )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L47) **init_declarator** `hGLOBAL = ::GlobalAlloc ( GMEM_ZEROINIT\|GMEM_MOVEABLE, ROL_SIZE )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L48) **binary_expression** `hGLOBAL == NULL`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L48) **if_statement** `if ( hGLOBAL == NULL )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L50) **call_expression** `_showLastError("<string>")`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L51) **call_expression** `::CloseClipboard()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L52) **return_statement** `return NULL;`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L55) **call_expression** `::GlobalLock ( hGLOBAL )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L55) **init_declarator** `pBUFFER = ::GlobalLock ( hGLOBAL )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L56) **if_statement** `if ( pBUFFER )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L59) **call_expression** `memcpy ( pBUFFER, &sHEAD, sizeof(sHEAD) )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L59) **sizeof_expression** `sizeof(sHEAD)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L61) **call_expression** `::GlobalUnlock(hGLOBAL)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L64) **return_statement** `return hGLOBAL;`

### ClearGlobalAlloc — [L67–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L67-L72)

`void ClearGlobalAlloc ( HANDLE hROL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **binary_expression** `hROL==0`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **binary_expression** `hROL==0 \|\| hROL==HANDLE(-1)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **binary_expression** `hROL==HANDLE(-1)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **call_expression** `HANDLE(-1)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **if_statement** `if ( hROL==0 \|\| hROL==HANDLE(-1) )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69) **return_statement** `return;`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L71) **call_expression** `GlobalFree ( hROL )`

### EmptyClipboard — [L74–80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L74-L80)

`void EmptyClipboard ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L76) **binary_expression** `::OpenClipboard( NULL ) == FALSE`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L76) **call_expression** `::OpenClipboard( NULL )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L76) **if_statement** `if( ::OpenClipboard( NULL ) == FALSE )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L76) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L78) **call_expression** `::SetClipboardData ( uROLFORMAT, NULL )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L79) **call_expression** `::CloseClipboard()`

### InitClipboard — [L82–92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L82-L92)

`bool InitClipboard ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L84) **assignment_expression** `uROLFORMAT = ::RegisterClipboardFormat(ROL_NAME)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L84) **call_expression** `::RegisterClipboardFormat(ROL_NAME)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L85) **binary_expression** `uROLFORMAT==0`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L85) **if_statement** `if ( uROLFORMAT==0 )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L87) **call_expression** `_showLastError("<string>")`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L88) **return_statement** `return false;`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L91) **return_statement** `return true;`

### PutClipboard — [L94–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L94-L124)

`HANDLE PutClipboard ( HWND hwnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L96) **init_declarator** `hResult = NULL`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L98) **call_expression** `::OpenClipboard(hwnd)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L98) **if_statement** `if (::OpenClipboard(hwnd))`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L100) **call_expression** `::EmptyClipboard()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L102) **call_expression** `NewGlobalAlloc()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L102) **init_declarator** `hGLOBAL = NewGlobalAlloc()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L103) **if_statement** `if ( !hGLOBAL )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L103) **unary_expression** `!hGLOBAL`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L105) **call_expression** `::CloseClipboard()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L106) **return_statement** `return NULL;`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L109) **assignment_expression** `hResult = ::SetClipboardData ( uROLFORMAT, hGLOBAL )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L109) **call_expression** `::SetClipboardData ( uROLFORMAT, hGLOBAL )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L110) **binary_expression** `hResult == NULL`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L110) **if_statement** `if (hResult == NULL)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L112) **call_expression** `_showLastError("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L113) **call_expression** `::CloseClipboard()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L115) **call_expression** `ClearGlobalAlloc ( hGLOBAL )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L117) **return_statement** `return NULL;`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L120) **call_expression** `::CloseClipboard()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L123) **return_statement** `return hResult;`

### GetClipboard — [L126–145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L126-L145)

`HANDLE GetClipboard ( HWND hwnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L128) **init_declarator** `hResult = NULL`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L130) **call_expression** `::OpenClipboard(hwnd)`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L130) **if_statement** `if (::OpenClipboard(hwnd))`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L132) **assignment_expression** `hResult = ::GetClipboardData ( uROLFORMAT )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L132) **call_expression** `::GetClipboardData ( uROLFORMAT )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L133) **binary_expression** `hResult == NULL`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L133) **if_statement** `if (hResult == NULL)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L136) **call_expression** `::CloseClipboard()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L138) **return_statement** `return NULL;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L141) **call_expression** `::CloseClipboard()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L144) **return_statement** `return hResult;`

### CheckClipboard — [L147–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L147-L166)

`bool CheckClipboard ( HANDLE hROL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **binary_expression** `hROL==0`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **binary_expression** `hROL==0 \|\| hROL==HANDLE(-1)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **binary_expression** `hROL==HANDLE(-1)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **call_expression** `HANDLE(-1)`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **if_statement** `if ( hROL==0 \|\| hROL==HANDLE(-1) )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149) **return_statement** `return false;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L153) **call_expression** `::GlobalLock ( hROL )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L153) **init_declarator** `pBUFFER = ::GlobalLock ( hROL )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L154) **if_statement** `if ( !pBUFFER )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L154) **return_statement** `return false;`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L154) **unary_expression** `!pBUFFER`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L156) **call_expression** `memcpy ( &sHEAD, pBUFFER, sizeof(sHEAD) )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L156) **sizeof_expression** `sizeof(sHEAD)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L157) **call_expression** `::GlobalUnlock(hROL)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L159) **init_declarator** `cROL(sHEAD.tLANCH)`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L161) **call_expression** `CTime::GetCurrentTime()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L161) **init_declarator** `cCUR = CTime::GetCurrentTime()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L162) **assignment_expression** `cROL += CTimeSpan ( 0, 0, 5, 0 )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L162) **call_expression** `CTimeSpan ( 0, 0, 5, 0 )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L163) **binary_expression** `cROL < cCUR`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L163) **if_statement** `if ( cROL < cCUR )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L163) **return_statement** `return false;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L165) **return_statement** `return true;`

### RolHeadCheck — [L168–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L168-L180)

`bool RolHeadCheck ( HWND hwnd )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L170) **call_expression** `GetClipboard(hwnd)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L170) **init_declarator** `hROL = GetClipboard(hwnd)`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L171) **if_statement** `if ( !hROL )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L171) **return_statement** `return false;`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L171) **unary_expression** `!hROL`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L173) **call_expression** `CheckClipboard ( hROL )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L173) **init_declarator** `bCHECK = CheckClipboard ( hROL )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L175) **call_expression** `ClearGlobalAlloc ( hROL )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L177) **call_expression** `EmptyClipboard ()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L179) **return_statement** `return bCHECK;`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L13) **init_declarator** `ROL_NAME[] = "<string>"`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L14) **call_expression** `(UINT)(-1)`
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L14) **init_declarator** `uROLFORMAT = (UINT)(-1)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L19) **binary_expression** `ROL_SIZE-sizeof(__time64_t)`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L19) **sizeof_expression** `sizeof(__time64_t)`

## Call-name cross-reference candidates
- [`CTimeSpan`](../../symbols/66.md#sym-666a8e3810a59d705d9bcce0ca3f8115aacd28aa): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L162)
- [`CheckClipboard`](../../symbols/05.md#sym-05b6d9df063c53052a524e14f9f683838c910146): [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L173)
- [`ClearGlobalAlloc`](../../symbols/d7.md#sym-d74630e51b51f09156e6fa2021d764e05b29bab7): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L115), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L175)
- [`CloseClipboard`](../../symbols/7a.md#sym-7a2fb38e8a98a761556499b228109a53fec44674): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L51), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L79), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L105), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L113), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L120), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L136), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L141)
- [`EmptyClipboard`](../../symbols/6b.md#sym-6b935bfcf45b92445936931220051cb819c2fc5b): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L100), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L177)
- [`GetClipboard`](../../symbols/1f.md#sym-1f45e03a203949e68c45bdc605f4acfd96b9a475): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L170)
- [`GetClipboardData`](../../symbols/2f.md#sym-2f85726b086935b30f918a2ac54799c6797f25c0): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L132)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L23), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L161)
- [`GetLastError`](../../symbols/01.md#sym-014f95e7fe494efb615cafb9df74edca26637353): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L33)
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L24)
- [`GlobalAlloc`](../../symbols/24.md#sym-240acfbbf20ecc23d32a755b89f3059599c547b8): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L47)
- [`GlobalFree`](../../symbols/ed.md#sym-ede0551267f77cef9de777e6beff3c24584a1ae8): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L71)
- [`GlobalLock`](../../symbols/3e.md#sym-3ea516082f5e424cc250af09876b7d35046602c2): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L55), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L153)
- [`GlobalUnlock`](../../symbols/75.md#sym-756fd09d079c01d3715606266738b21f8c53436a): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L61), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L157)
- [`HANDLE`](../../symbols/0b.md#sym-0b19d1e1b8a5918571f9c9d135638b9f04547d8f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L69), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L149)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L41)
- [`NewGlobalAlloc`](../../symbols/63.md#sym-63e487d4e636d23ba25e3c075af35233c2cecd49): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L102)
- [`OpenClipboard`](../../symbols/df.md#sym-df2b01e2b99aa4d4e5712e81645b021f50979263): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L76), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L98), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L130)
- [`RegisterClipboardFormat`](../../symbols/4a.md#sym-4a507b2dd3b4bdac64d92080bd5e1250ad907c04): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L84)
- [`SetClipboardData`](../../symbols/4c.md#sym-4c327a0d28f8e895964607ac91a14dd3597c6733): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L78), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L109)
- [`UINT`](../../symbols/c7.md#sym-c710015e919de9398203f722f1db05a3c86586b2): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L14)
- [`_showLastError`](../../symbols/56.md#sym-56caae28d700f7fc84de20246d4eb21404089ac5): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L50), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L87), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L112)
- [`_snprintf`](../../symbols/8d.md#sym-8ddb2b1dc01bf944dd74b31d99f38da69c8c1ea5): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L36)
- [`memcpy`](../../symbols/ff.md#sym-ff9275abd177c4905b017e7c30789c6bd0fddff8): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L27), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L59), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L156)
- [`memset`](../../symbols/61.md#sym-61bbf3109c1e94ed8b133f4a777d9b1b1396e235): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L26)
- [`strlen`](../../symbols/6c.md#sym-6c19df52f4536474beeb594b4c186a34750bfbba): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L27)

## Lexical fallback (review macro or parser coverage)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/rol_clipboard.cpp#L12) `enum { ROL_SIZE = 256, };`
