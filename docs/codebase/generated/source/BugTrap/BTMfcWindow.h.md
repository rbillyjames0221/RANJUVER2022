# RanSource/BugTrap/BTMfcWindow.h

Source: [RanSource/BugTrap/BTMfcWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h)

- Encoding: `utf-8-sig`; lines: 140
- Parsed function definitions: 9; syntax errors: 1
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L16-L17) **preproc_def** `#define _BTMFCWINDOW_H_`
- [L35–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L35-L36) **preproc_def** `#define _BTWND_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), BASE_CLASS`
- [L41–68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L41-L68) **class_specifier** `BTWindow`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L47) **declaration** `explicit BTWindow(T1 param1)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L50) **declaration** `BTWindow(T1 param1, T2 param2)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L53) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L56) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3, T4 param4)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L59) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3, T4 param4, T5 param5)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L61) **field_declaration** `virtual LRESULT WindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L65) **field_declaration** `LRESULT PrivWindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L67) **declaration** `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`

## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L15) `#ifndef _BTMFCWINDOW_H_`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L16) `#define _BTMFCWINDOW_H_`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L20) `#ifndef _BUGTRAP_H_`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L24) `#ifndef __cplusplus`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L26) `#endif`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L28) `#ifndef __AFX_H__`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L30) `#endif`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L35) `#define _BTWND_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), BASE_CLASS`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L70) `#undef _BTWND_INITIALIZER_`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L93) `#ifdef _EXCEPTION_`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L98) `#ifdef _UNICODE`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L107) `#else`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L109) `#endif`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L115) `#endif`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L136) `#ifndef BT_DO_NOT_USE_DEFAULT_NAMESPACES`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L138) `#endif`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L140) `#endif`

## Function list
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L44) `BTWindow(void) _BTWND_INITIALIZER_ ()` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L47) `_BTWND_INITIALIZER_ (param1)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L50) `_BTWND_INITIALIZER_ (param1, param2)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L53) `_BTWND_INITIALIZER_ (param1, param2, param3)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L56) `_BTWND_INITIALIZER_ (param1, param2, param3, param4)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L59) `_BTWND_INITIALIZER_ (param1, param2, param3, param4, param5)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L79–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L79-L116) `LRESULT BTWindow<BASE_CLASS>::PrivWindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`PrivWindowProc`](../../symbols/72.md#sym-72508c6c8912f68a203b9b70136421e9d17bbdbe)
- [L94–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L94-L114) `catch (exception& rException)` → [`catch`](../../symbols/9e.md#sym-9ebad64e5d2b9542779537fce0354f34c099e7ff)
- [L125–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L125-L132) `LRESULT BTWindow<BASE_CLASS>::WindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`WindowProc`](../../symbols/09.md#sym-093c0d0fffa61460d0706983f633c1c76119f23c)

### _BTWND_INITIALIZER_ — [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L44)

`BTWindow(void) _BTWND_INITIALIZER_ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L47)

`_BTWND_INITIALIZER_ (param1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L50)

`_BTWND_INITIALIZER_ (param1, param2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L53)

`_BTWND_INITIALIZER_ (param1, param2, param3)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L56)

`_BTWND_INITIALIZER_ (param1, param2, param3, param4)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L59)

`_BTWND_INITIALIZER_ (param1, param2, param3, param4, param5)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BTWindow<BASE_CLASS>::PrivWindowProc — [L79–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L79-L116)

`LRESULT BTWindow<BASE_CLASS>::PrivWindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L80) **try_statement** `try`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L81) **call_expression** `BASE_CLASS::WindowProc(uMsg, wParam, lParam)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L81) **return_statement** `return BASE_CLASS::WindowProc(uMsg, wParam, lParam);`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L82) **catch_clause** `catch (CException* pException)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83) **call_expression** `ASSERT(pException->IsKindOf(RUNTIME_CLASS(CException)))`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83) **call_expression** `RUNTIME_CLASS(CException)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83) **call_expression** `pException->IsKindOf(RUNTIME_CLASS(CException))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86) **binary_expression** `sizeof(szErrorMessage) / sizeof(TCHAR)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86) **call_expression** `pException->GetErrorMessage(szErrorMessage, sizeof(szErrorMessage) / sizeof(TCHAR))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86) **if_statement** `if (pException->GetErrorMessage(szErrorMessage, sizeof(szErrorMessage) / sizeof(TCHAR)))`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86) **sizeof_expression** `sizeof(TCHAR)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86) **sizeof_expression** `sizeof(szErrorMessage)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L87) **call_expression** `BT_SetUserMessage(szErrorMessage)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L88) **call_expression** `pException->Delete()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L89) **assignment_expression** `m_pfnFilter = &BT_CppFilter`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L91) **throw_statement** `throw;`

### catch — [L94–114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L94-L114)

`catch (exception& rException)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L96) **call_expression** `rException.what()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L96) **init_declarator** `* pszErrorMessageA = rException.what()`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L97) **binary_expression** `*pszErrorMessageA != "<string>"`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L97) **binary_expression** `pszErrorMessageA != NULL`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L97) **binary_expression** `pszErrorMessageA != NULL && *pszErrorMessageA != "<string>"`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L97) **if_statement** `if (pszErrorMessageA != NULL && *pszErrorMessageA != "<string>")`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L99) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L99) **init_declarator** `dwErrorMessageSizeW = MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101) **binary_expression** `dwErrorMessageSizeW * sizeof(WCHAR)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101) **call_expression** `malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101) **cast_expression** `(WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101) **init_declarator** `* pszErrorMessageW = (WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101) **sizeof_expression** `sizeof(WCHAR)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L102) **binary_expression** `pszErrorMessageW != NULL`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L102) **if_statement** `if (pszErrorMessageW != NULL)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L103) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, pszErrorMessageW, dwErrorMessageSizeW)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L104) **call_expression** `BT_SetUserMessage(pszErrorMessageW)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L105) **call_expression** `free(pszErrorMessageW)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L108) **call_expression** `BT_SetUserMessage(pszErrorMessageA)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L111) **assignment_expression** `m_pfnFilter = &BT_CppFilter`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L113) **throw_statement** `throw;`

### BTWindow<BASE_CLASS>::WindowProc — [L125–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L125-L132)

`LRESULT BTWindow<BASE_CLASS>::WindowProc(UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L127) **call_expression** `PrivWindowProc(uMsg, wParam, lParam)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L127) **return_statement** `return PrivWindowProc(uMsg, wParam, lParam);`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L128) **call_expression** `(*m_pfnFilter)(GetExceptionInformation())`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L128) **call_expression** `GetExceptionInformation()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L129) **assignment_expression** `m_pfnFilter = &BT_SehFilter`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L130) **return_statement** `return 0;`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83)
- [`BT_SetUserMessage`](../../symbols/d2.md#sym-d2c92c168299dc1d2bf462732757389d9389bedc): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L87), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L104), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L108)
- [`Delete`](../../symbols/f6.md#sym-f6fdbe48dc54dd86f63097a03bd24094dedd713a): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L88)
- [`GetErrorMessage`](../../symbols/63.md#sym-6310da54b9435d8290eb4434f495bcdf7f30bcd7): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L86)
- [`GetExceptionInformation`](../../symbols/2d.md#sym-2d37998c80f7ae8b143bb113724ee505226a96f6): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L128)
- [`IsKindOf`](../../symbols/b2.md#sym-b2de38b3d874d85691aa6e4b10ccbe66b0b4d4ef): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83)
- [`MultiByteToWideChar`](../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L99), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L103)
- [`PrivWindowProc`](../../symbols/72.md#sym-72508c6c8912f68a203b9b70136421e9d17bbdbe): [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L127)
- [`RUNTIME_CLASS`](../../symbols/17.md#sym-17f9b5a85f8d0e8c79c3ef4fd46d16194aea7129): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L83)
- [`WindowProc`](../../symbols/09.md#sym-093c0d0fffa61460d0706983f633c1c76119f23c): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L81)
- [`free`](../../symbols/4f.md#sym-4ff88aaddbd209d8026924c2cc2836b408698823): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L105)
- [`m_pfnFilter`](../../symbols/2a.md#sym-2a1f1457859c7c78888a72b370b0dc767c4349e3): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L128)
- [`malloc`](../../symbols/da.md#sym-da9a1c48d66a548e9b603740fb063b6f9faad86c): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L101)
- [`what`](../../symbols/a1.md#sym-a110e6b9a361653a042e3f5dfbac4c6105693789): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L96)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L25) `#error C++ compiler is required`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L67) `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`

## Parser issue locations
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTMfcWindow.h#L44) ERROR
