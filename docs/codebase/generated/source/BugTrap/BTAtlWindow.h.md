# RanSource/BugTrap/BTAtlWindow.h

Source: [RanSource/BugTrap/BTAtlWindow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h)

- Encoding: `utf-8-sig`; lines: 303
- Parsed function definitions: 20; syntax errors: 6
- Project membership: [RanSource/BugTrap/BugTrap.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BugTrap.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Types, fields, declarations, enumerators and macros
- [L16–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L16-L17) **preproc_def** `#define _BTATLWINDOW_H_`
- [L36–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L36-L37) **preproc_def** `#define _BTWND_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), m_pfnBaseWndProc(BASE_CLASS::GetWindowProc()), BASE_CLASS`
- [L38–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L38-L39) **preproc_def** `#define _BTWND_INITIALIZER_ : m_pfnBaseWndProc(BASE_CLASS::GetWindowProc()), BASE_CLASS`
- [L45–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L45-L78) **class_specifier** `BTWindow`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L51) **declaration** `explicit BTWindow(T1 param1)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L54) **declaration** `BTWindow(T1 param1, T2 param2)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L57) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L60) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3, T4 param4)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L63) **declaration** `BTWindow(T1 param1, T2 param2, T3 param3, T4 param4, T5 param5)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L65) **field_declaration** `static LRESULT CALLBACK WindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L67) **field_declaration** `virtual WNDPROC GetWindowProc(void);`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L72) **field_declaration** `LRESULT PrivWindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L74) **declaration** `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L77) **field_declaration** `WNDPROC m_pfnBaseWndProc;`
- [L167–168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L167-L168) **preproc_def** `#define _BTDLG_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), m_pfnBaseDlgProc(BASE_CLASS::GetDialogProc()), BASE_CLASS`
- [L169–170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L169-L170) **preproc_def** `#define _BTDLG_INITIALIZER_ : m_pfnBaseDlgProc(BASE_CLASS::GetDialogProc()), BASE_CLASS`
- [L176–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L176-L209) **class_specifier** `BTDialog`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L182) **declaration** `explicit BTDialog(T1 param1)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L185) **declaration** `BTDialog(T1 param1, T2 param2)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L188) **declaration** `BTDialog(T1 param1, T2 param2, T3 param3)`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L191) **declaration** `BTDialog(T1 param1, T2 param2, T3 param3, T4 param4)`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L194) **declaration** `BTDialog(T1 param1, T2 param2, T3 param3, T4 param4, T5 param5)`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L196) **field_declaration** `static INT_PTR CALLBACK DialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L198) **field_declaration** `virtual DLGPROC GetDialogProc(void);`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L203) **field_declaration** `INT_PTR PrivDialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam);`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L205) **declaration** `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L208) **field_declaration** `DLGPROC m_pfnBaseDlgProc;`

## Conditional compilation and directives
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L15) `#ifndef _BTATLWINDOW_H_`
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L16) `#define _BTATLWINDOW_H_`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L20) `#ifndef _BUGTRAP_H_`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L22) `#endif`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L24) `#ifndef __cplusplus`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L26) `#endif`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L28) `#ifndef __ATLWIN_H__`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L30) `#endif`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L35) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L36) `#define _BTWND_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), m_pfnBaseWndProc(BASE_CLASS::GetWindowProc()), BASE_CLASS`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L37) `#else`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L38) `#define _BTWND_INITIALIZER_ : m_pfnBaseWndProc(BASE_CLASS::GetWindowProc()), BASE_CLASS`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L39) `#endif`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L70) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L75) `#endif`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L80) `#undef _BTWND_INITIALIZER_`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L91) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L104) `#ifndef _ATL_NO_EXCEPTIONS`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L110) `#endif`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L111) `#ifdef _EXCEPTION_`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L116) `#ifdef _UNICODE`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L125) `#else`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L127) `#endif`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L133) `#endif`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L135) `#endif`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L150) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L157) `#else`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L163) `#endif`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L166) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L167) `#define _BTDLG_INITIALIZER_ : m_pfnFilter(&BT_SehFilter), m_pfnBaseDlgProc(BASE_CLASS::GetDialogProc()), BASE_CLASS`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L168) `#else`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L169) `#define _BTDLG_INITIALIZER_ : m_pfnBaseDlgProc(BASE_CLASS::GetDialogProc()), BASE_CLASS`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L170) `#endif`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L201) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L206) `#endif`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L211) `#undef _BTDLG_INITIALIZER_`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L222) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L235) `#ifndef _ATL_NO_EXCEPTIONS`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L241) `#endif`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L242) `#ifdef _EXCEPTION_`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L247) `#ifdef _UNICODE`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L256) `#else`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L258) `#endif`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L264) `#endif`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L266) `#endif`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L281) `#if ! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L288) `#else`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L294) `#endif`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L299) `#ifndef BT_DO_NOT_USE_DEFAULT_NAMESPACES`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L301) `#endif`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L303) `#endif`

## Function list
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L48) `BTWindow(void) _BTWND_INITIALIZER_ ()` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L51) `_BTWND_INITIALIZER_ (param1)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L54) `_BTWND_INITIALIZER_ (param1, param2)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L57) `_BTWND_INITIALIZER_ (param1, param2, param3)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L60) `_BTWND_INITIALIZER_ (param1, param2, param3, param4)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L63) `_BTWND_INITIALIZER_ (param1, param2, param3, param4, param5)` → [`_BTWND_INITIALIZER_`](../../symbols/2f.md#sym-2f420808d5587822db1ef7d36eeb08006c648895)
- [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L86-L89) `inline WNDPROC BTWindow<BASE_CLASS>::GetWindowProc()` → [`GetWindowProc`](../../symbols/06.md#sym-06fe947063496a11cbcccc45b18b743194d22837)
- [L100–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L100-L134) `LRESULT BTWindow<BASE_CLASS>::PrivWindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`PrivWindowProc`](../../symbols/72.md#sym-72508c6c8912f68a203b9b70136421e9d17bbdbe)
- [L112–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L112-L132) `catch (exception& rException)` → [`catch`](../../symbols/9e.md#sym-9ebad64e5d2b9542779537fce0354f34c099e7ff)
- [L145–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L145-L164) `LRESULT BTWindow<BASE_CLASS>::WindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`WindowProc`](../../symbols/09.md#sym-093c0d0fffa61460d0706983f633c1c76119f23c)
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L179) `BTDialog(void) _BTDLG_INITIALIZER_ ()` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L182) `_BTDLG_INITIALIZER_ (param1)` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L185) `_BTDLG_INITIALIZER_ (param1, param2)` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L188) `_BTDLG_INITIALIZER_ (param1, param2, param3)` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L191) `_BTDLG_INITIALIZER_ (param1, param2, param3, param4)` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L194) `_BTDLG_INITIALIZER_ (param1, param2, param3, param4, param5)` → [`_BTDLG_INITIALIZER_`](../../symbols/c4.md#sym-c498c7c70eb4084f2f3d6a8c40e5434c3c2a64ec)
- [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L217-L220) `inline DLGPROC BTDialog<BASE_CLASS>::GetDialogProc()` → [`GetDialogProc`](../../symbols/5e.md#sym-5ef4a42745b44459af652e684a019900e4b4da90)
- [L231–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L231-L265) `INT_PTR BTDialog<BASE_CLASS>::PrivDialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`PrivDialogProc`](../../symbols/62.md#sym-62fb9f91b0f2745b1dedbe5593e222ee0654b4e9)
- [L243–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L243-L263) `catch (exception& rException)` → [`catch`](../../symbols/9e.md#sym-9ebad64e5d2b9542779537fce0354f34c099e7ff)
- [L276–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L276-L295) `INT_PTR BTDialog<BASE_CLASS>::DialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)` → [`DialogProc`](../../symbols/d3.md#sym-d349a7666a0cfdf51b5491a1708f16a0b7b8852c)

### _BTWND_INITIALIZER_ — [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L48)

`BTWindow(void) _BTWND_INITIALIZER_ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L51)

`_BTWND_INITIALIZER_ (param1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L54)

`_BTWND_INITIALIZER_ (param1, param2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L57)

`_BTWND_INITIALIZER_ (param1, param2, param3)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L60)

`_BTWND_INITIALIZER_ (param1, param2, param3, param4)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTWND_INITIALIZER_ — [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L63)

`_BTWND_INITIALIZER_ (param1, param2, param3, param4, param5)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BTWindow<BASE_CLASS>::GetWindowProc — [L86–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L86-L89)

`inline WNDPROC BTWindow<BASE_CLASS>::GetWindowProc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L88) **return_statement** `return &WindowProc;`

### BTWindow<BASE_CLASS>::PrivWindowProc — [L100–134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L100-L134)

`LRESULT BTWindow<BASE_CLASS>::PrivWindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L101) **try_statement** `try`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L102) **call_expression** `(*m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L102) **return_statement** `return (*m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam);`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L105) **catch_clause** `catch (CAtlException& rException)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L106) **call_expression** `BT_SetUserMessageFromCode(rException.m_hr)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L108) **throw_statement** `throw;`

### catch — [L112–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L112-L132)

`catch (exception& rException)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L114) **call_expression** `rException.what()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L114) **init_declarator** `* pszErrorMessageA = rException.what()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L115) **binary_expression** `*pszErrorMessageA != "<string>"`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L115) **binary_expression** `pszErrorMessageA != NULL`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L115) **binary_expression** `pszErrorMessageA != NULL && *pszErrorMessageA != "<string>"`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L115) **if_statement** `if (pszErrorMessageA != NULL && *pszErrorMessageA != "<string>")`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L117) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L117) **init_declarator** `dwErrorMessageSizeW = MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119) **binary_expression** `dwErrorMessageSizeW * sizeof(WCHAR)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119) **call_expression** `malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119) **cast_expression** `(WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119) **init_declarator** `* pszErrorMessageW = (WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119) **sizeof_expression** `sizeof(WCHAR)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L120) **binary_expression** `pszErrorMessageW != NULL`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L120) **if_statement** `if (pszErrorMessageW != NULL)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L121) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, pszErrorMessageW, dwErrorMessageSizeW)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L122) **call_expression** `BT_SetUserMessage(pszErrorMessageW)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L123) **call_expression** `free(pszErrorMessageW)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L126) **call_expression** `BT_SetUserMessage(pszErrorMessageA)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L129) **assignment_expression** `m_pfnFilter = &BT_CppFilter`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L131) **throw_statement** `throw;`

### BTWindow<BASE_CLASS>::WindowProc — [L145–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L145-L164)

`LRESULT BTWindow<BASE_CLASS>::WindowProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L149) **cast_expression** `(BTWindow*)hWnd`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L149) **init_declarator** `* pThis = (BTWindow*)hWnd`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L150) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L150) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L152) **call_expression** `pThis->PrivWindowProc(hWnd, uMsg, wParam, lParam)`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L152) **return_statement** `return pThis->PrivWindowProc(hWnd, uMsg, wParam, lParam);`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L153) **call_expression** `(*pThis->m_pfnFilter)(GetExceptionInformation())`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L153) **call_expression** `GetExceptionInformation()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L154) **assignment_expression** `pThis->m_pfnFilter = &BT_SehFilter`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L155) **return_statement** `return 0;`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L159) **call_expression** `(*pThis->m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam)`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L159) **return_statement** `return (*pThis->m_pfnBaseWndProc)(hWnd, uMsg, wParam, lParam);`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L160) **call_expression** `BT_SehFilter(GetExceptionInformation())`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L160) **call_expression** `GetExceptionInformation()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L161) **return_statement** `return 0;`

### _BTDLG_INITIALIZER_ — [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L179)

`BTDialog(void) _BTDLG_INITIALIZER_ ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTDLG_INITIALIZER_ — [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L182)

`_BTDLG_INITIALIZER_ (param1)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTDLG_INITIALIZER_ — [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L185)

`_BTDLG_INITIALIZER_ (param1, param2)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTDLG_INITIALIZER_ — [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L188)

`_BTDLG_INITIALIZER_ (param1, param2, param3)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTDLG_INITIALIZER_ — [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L191)

`_BTDLG_INITIALIZER_ (param1, param2, param3, param4)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### _BTDLG_INITIALIZER_ — [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L194)

`_BTDLG_INITIALIZER_ (param1, param2, param3, param4, param5)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### BTDialog<BASE_CLASS>::GetDialogProc — [L217–220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L217-L220)

`inline DLGPROC BTDialog<BASE_CLASS>::GetDialogProc()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L219) **return_statement** `return &DialogProc;`

### BTDialog<BASE_CLASS>::PrivDialogProc — [L231–265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L231-L265)

`INT_PTR BTDialog<BASE_CLASS>::PrivDialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L232) **try_statement** `try`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L233) **call_expression** `(*m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam)`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L233) **return_statement** `return (*m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam);`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L236) **catch_clause** `catch (CAtlException& rException)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L237) **call_expression** `BT_SetUserMessageFromCode(rException.m_hr)`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L239) **throw_statement** `throw;`

### catch — [L243–263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L243-L263)

`catch (exception& rException)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L245) **call_expression** `rException.what()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L245) **init_declarator** `* pszErrorMessageA = rException.what()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L246) **binary_expression** `*pszErrorMessageA != "<string>"`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L246) **binary_expression** `pszErrorMessageA != NULL`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L246) **binary_expression** `pszErrorMessageA != NULL && *pszErrorMessageA != "<string>"`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L246) **if_statement** `if (pszErrorMessageA != NULL && *pszErrorMessageA != "<string>")`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L248) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L248) **init_declarator** `dwErrorMessageSizeW = MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, NULL, 0)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250) **binary_expression** `dwErrorMessageSizeW * sizeof(WCHAR)`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250) **call_expression** `malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250) **cast_expression** `(WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250) **init_declarator** `* pszErrorMessageW = (WCHAR*)malloc(dwErrorMessageSizeW * sizeof(WCHAR))`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250) **sizeof_expression** `sizeof(WCHAR)`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L251) **binary_expression** `pszErrorMessageW != NULL`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L251) **if_statement** `if (pszErrorMessageW != NULL)`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L252) **call_expression** `MultiByteToWideChar(CP_ACP, 0, pszErrorMessageA, -1, pszErrorMessageW, dwErrorMessageSizeW)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L253) **call_expression** `BT_SetUserMessage(pszErrorMessageW)`
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L254) **call_expression** `free(pszErrorMessageW)`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L257) **call_expression** `BT_SetUserMessage(pszErrorMessageA)`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L260) **assignment_expression** `m_pfnFilter = &BT_CppFilter`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L262) **throw_statement** `throw;`

### BTDialog<BASE_CLASS>::DialogProc — [L276–295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L276-L295)

`INT_PTR BTDialog<BASE_CLASS>::DialogProc(HWND hWnd, UINT uMsg, WPARAM wParam, LPARAM lParam)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L280) **cast_expression** `(BTDialog*)hWnd`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L280) **init_declarator** `* pThis = (BTDialog*)hWnd`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L281) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L281) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L283) **call_expression** `pThis->PrivDialogProc(hWnd, uMsg, wParam, lParam)`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L283) **return_statement** `return pThis->PrivDialogProc(hWnd, uMsg, wParam, lParam);`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L284) **call_expression** `(*pThis->m_pfnFilter)(GetExceptionInformation())`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L284) **call_expression** `GetExceptionInformation()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L285) **assignment_expression** `pThis->m_pfnFilter = &BT_SehFilter`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L286) **return_statement** `return 0;`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L290) **call_expression** `(*pThis->m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam)`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L290) **return_statement** `return (*pThis->m_pfnBaseDlgProc)(hWnd, uMsg, wParam, lParam);`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L291) **call_expression** `BT_SehFilter(GetExceptionInformation())`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L291) **call_expression** `GetExceptionInformation()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L292) **return_statement** `return 0;`

## Global, member initializer and inline expression evidence
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L35) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L35) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L70) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L70) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L91) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L91) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L166) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L166) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L201) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L201) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L222) **binary_expression** `! defined _ATL_NO_EXCEPTIONS \|\| defined _EXCEPTION_`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L222) **unary_expression** `! defined _ATL_NO_EXCEPTIONS`

## Call-name cross-reference candidates
- [`BT_SehFilter`](../../symbols/e8.md#sym-e857d5fa81d851d499b948026d11cc11d38e0620): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L160), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L291)
- [`BT_SetUserMessage`](../../symbols/d2.md#sym-d2c92c168299dc1d2bf462732757389d9389bedc): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L122), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L126), [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L253), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L257)
- [`BT_SetUserMessageFromCode`](../../symbols/fd.md#sym-fd05c990aa98e1b415408db044bba9517f5cea29): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L106), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L237)
- [`GetExceptionInformation`](../../symbols/2d.md#sym-2d37998c80f7ae8b143bb113724ee505226a96f6): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L153), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L160), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L284), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L291)
- [`MultiByteToWideChar`](../../symbols/52.md#sym-521b4d34287cd8038dacba8301501692a37c7278): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L117), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L121), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L248), [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L252)
- [`PrivDialogProc`](../../symbols/62.md#sym-62fb9f91b0f2745b1dedbe5593e222ee0654b4e9): [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L283)
- [`PrivWindowProc`](../../symbols/72.md#sym-72508c6c8912f68a203b9b70136421e9d17bbdbe): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L152)
- [`free`](../../symbols/4f.md#sym-4ff88aaddbd209d8026924c2cc2836b408698823): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L123), [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L254)
- [`m_pfnBaseDlgProc`](../../symbols/ae.md#sym-ae84a2b8e9695ced056a24eef94dd957331e8023): [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L233), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L290)
- [`m_pfnBaseWndProc`](../../symbols/03.md#sym-03fb79ee67447843445531f1b2c6fc5a48ef9c9a): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L102), [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L159)
- [`m_pfnFilter`](../../symbols/2a.md#sym-2a1f1457859c7c78888a72b370b0dc767c4349e3): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L153), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L284)
- [`malloc`](../../symbols/da.md#sym-da9a1c48d66a548e9b603740fb063b6f9faad86c): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L119), [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L250)
- [`what`](../../symbols/a1.md#sym-a110e6b9a361653a042e3f5dfbac4c6105693789): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L114), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L245)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L25) `#error C++ compiler is required`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L74) `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L205) `LONG (CALLBACK * m_pfnFilter)(PEXCEPTION_POINTERS pExceptionPointers);`

## Parser issue locations
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L48) ERROR
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L65) ERROR
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L104) ERROR
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L179) ERROR
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L196) ERROR
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/BugTrap/BTAtlWindow.h#L235) ERROR
