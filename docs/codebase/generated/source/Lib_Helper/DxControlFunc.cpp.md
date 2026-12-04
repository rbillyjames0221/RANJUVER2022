# RanSource/Lib_Helper/DxControlFunc.cpp

Source: [RanSource/Lib_Helper/DxControlFunc.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp)

- Encoding: `utf-8-sig`; lines: 65
- Parsed function definitions: 4; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L1) `stdafx.h` — relative-exact: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L2) `afxcmn.h` — external/unresolved
- [L3](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L3) `DxControlFunc.h` — relative-exact: [RanSource/Lib_Helper/DxControlFunc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.h)

## Types, fields, declarations, enumerators and macros
- [L7–8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L7-L8) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L6) `#ifdef _DEBUG`
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L7) `#define new DEBUG_NEW`
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L8) `#endif`

## Function list
- [L10–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L10-L29) `HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, HTREEITEM &hCurItem, CString &StrFindItemText )` → [`FindTreeItem`](../../symbols/9b.md#sym-9bba48ed21c570db9b4b9f83307b13a5610222a4)
- [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L31-L36) `HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, CString StrFindItemText )` → [`FindTreeItem`](../../symbols/9b.md#sym-9bba48ed21c570db9b4b9f83307b13a5610222a4)
- [L38–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L38-L57) `HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, HTREEITEM &hCurItem, DWORD dwItemData )` → [`FindTreeItem`](../../symbols/9b.md#sym-9bba48ed21c570db9b4b9f83307b13a5610222a4)
- [L59–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L59-L64) `HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, DWORD dwItemData )` → [`FindTreeItem`](../../symbols/9b.md#sym-9bba48ed21c570db9b4b9f83307b13a5610222a4)

### FindTreeItem — [L10–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L10-L29)

`HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, HTREEITEM &hCurItem, CString &StrFindItemText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L12) **call_expression** `TreeCtrl.GetItemText ( hCurItem )`
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L12) **init_declarator** `&StrItemText = TreeCtrl.GetItemText ( hCurItem )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L13) **binary_expression** `StrItemText == StrFindItemText`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L13) **if_statement** `if ( StrItemText == StrFindItemText )`
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L13) **return_statement** `return hCurItem;`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L15) **call_expression** `TreeCtrl.ItemHasChildren ( hCurItem )`
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L15) **if_statement** `if ( TreeCtrl.ItemHasChildren ( hCurItem ) )`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L17) **call_expression** `TreeCtrl.GetChildItem ( hCurItem )`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L17) **init_declarator** `hChildItem = TreeCtrl.GetChildItem ( hCurItem )`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L19) **binary_expression** `hChildItem != NULL`
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L19) **while_statement** `while ( hChildItem != NULL )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L21) **call_expression** `FindTreeItem ( TreeCtrl, hChildItem, StrFindItemText )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L21) **init_declarator** `hFindItem = FindTreeItem ( TreeCtrl, hChildItem, StrFindItemText )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L22) **if_statement** `if ( hFindItem )`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L22) **return_statement** `return hFindItem;`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L24) **assignment_expression** `hChildItem = TreeCtrl.GetNextItem ( hChildItem, TVGN_NEXT )`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L24) **call_expression** `TreeCtrl.GetNextItem ( hChildItem, TVGN_NEXT )`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L28) **return_statement** `return NULL;`

### FindTreeItem — [L31–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L31-L36)

`HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, CString StrFindItemText )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L33) **call_expression** `TreeCtrl.GetRootItem()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L33) **init_declarator** `hRootItem = TreeCtrl.GetRootItem()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L35) **call_expression** `FindTreeItem ( TreeCtrl, hRootItem, StrFindItemText )`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L35) **return_statement** `return FindTreeItem ( TreeCtrl, hRootItem, StrFindItemText );`

### FindTreeItem — [L38–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L38-L57)

`HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, HTREEITEM &hCurItem, DWORD dwItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L40) **call_expression** `TreeCtrl.GetItemData ( hCurItem )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L40) **cast_expression** `(DWORD) TreeCtrl.GetItemData ( hCurItem )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L40) **init_declarator** `dwCurData = (DWORD) TreeCtrl.GetItemData ( hCurItem )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L41) **binary_expression** `dwCurData == dwItemData`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L41) **if_statement** `if ( dwCurData == dwItemData )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L41) **return_statement** `return hCurItem;`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L43) **call_expression** `TreeCtrl.ItemHasChildren ( hCurItem )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L43) **if_statement** `if ( TreeCtrl.ItemHasChildren ( hCurItem ) )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L45) **call_expression** `TreeCtrl.GetChildItem ( hCurItem )`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L45) **init_declarator** `hChildItem = TreeCtrl.GetChildItem ( hCurItem )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L47) **binary_expression** `hChildItem != NULL`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L47) **while_statement** `while ( hChildItem != NULL )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L49) **call_expression** `FindTreeItem ( TreeCtrl, hChildItem, dwItemData )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L49) **init_declarator** `hFindItem = FindTreeItem ( TreeCtrl, hChildItem, dwItemData )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L50) **if_statement** `if ( hFindItem )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L50) **return_statement** `return hFindItem;`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L52) **assignment_expression** `hChildItem = TreeCtrl.GetNextItem ( hChildItem, TVGN_NEXT )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L52) **call_expression** `TreeCtrl.GetNextItem ( hChildItem, TVGN_NEXT )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L56) **return_statement** `return NULL;`

### FindTreeItem — [L59–64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L59-L64)

`HTREEITEM FindTreeItem ( CTreeCtrl &TreeCtrl, DWORD dwItemData )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L61) **call_expression** `TreeCtrl.GetRootItem()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L61) **init_declarator** `hRootItem = TreeCtrl.GetRootItem()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L63) **call_expression** `FindTreeItem ( TreeCtrl, hRootItem, dwItemData )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L63) **return_statement** `return FindTreeItem ( TreeCtrl, hRootItem, dwItemData );`

## Call-name cross-reference candidates
- [`FindTreeItem`](../../symbols/9b.md#sym-9bba48ed21c570db9b4b9f83307b13a5610222a4): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L21), [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L35), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L49), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L63)
- [`GetChildItem`](../../symbols/70.md#sym-706e571bbedbb7c74fefd45d40b168b2e6400325): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L17), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L45)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L40)
- [`GetItemText`](../../symbols/e5.md#sym-e5b29e75da17bdaf7a1357693e67a660f2dd093c): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L12)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L24), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L52)
- [`GetRootItem`](../../symbols/a6.md#sym-a68eb8929e672bf239e3a96559b760186a8a2a58): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L33), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L61)
- [`ItemHasChildren`](../../symbols/50.md#sym-5089a2c0e7bae5140216edcd713f6fc1568b3d46): [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L15), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/DxControlFunc.cpp#L43)
