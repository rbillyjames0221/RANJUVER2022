# RanSource/Lib_Helper/CheckListBoxLog.cpp

Source: [RanSource/Lib_Helper/CheckListBoxLog.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp)

- Encoding: `utf-8-sig`; lines: 99
- Parsed function definitions: 3; syntax errors: 0
- Project membership: [RanSource/Lib_Helper/Lib_Helper.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/Lib_Helper.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L1) `StdAfx.h` — relative-casefold: [RanSource/Lib_Helper/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/stdafx.h)
- [L2](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L2) `checklistboxlog.h` — relative-casefold: [RanSource/Lib_Helper/CheckListBoxLog.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.h)

## Types, fields, declarations, enumerators and macros
- [L5–6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L5-L6) **preproc_def** `#define new DEBUG_NEW`

## Conditional compilation and directives
- [L4](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L4) `#ifdef _DEBUG`
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L5) `#define new DEBUG_NEW`
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L6) `#endif`

## Function list
- [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L11-L13) `CCheckListBoxLog::CCheckListBoxLog(void)` → [`CCheckListBoxLog`](../../symbols/c8.md#sym-c8564299931fc5abba21b762b5a2fa16a0b270fd)
- [L15–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L15-L17) `CCheckListBoxLog::~CCheckListBoxLog(void)` → [`~CCheckListBoxLog`](../../symbols/24.md#sym-24f6022527e028e5418d4b716e649c6958b3a585)
- [L19–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L19-L99) `void CCheckListBoxLog::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)` → [`DrawItem`](../../symbols/eb.md#sym-eb345a9a30fe25f862469b553e8b63baa84b7310)

### CCheckListBoxLog::CCheckListBoxLog — [L11–13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L11-L13)

`CCheckListBoxLog::CCheckListBoxLog(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCheckListBoxLog::~CCheckListBoxLog — [L15–17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L15-L17)

`CCheckListBoxLog::~CCheckListBoxLog(void)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CCheckListBoxLog::DrawItem — [L19–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L19-L99)

`void CCheckListBoxLog::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23) **binary_expression** `GetStyle() & (LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS)`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23) **binary_expression** `LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23) **call_expression** `GetStyle()`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23-L24) **binary_expression** `(GetStyle() & (LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS)) == (LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS)`
- [L23–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23-L24) **call_expression** `ASSERT((GetStyle() & (LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS)) == (LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS))`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L24) **binary_expression** `LBS_OWNERDRAWFIXED \| LBS_HASSTRINGS`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L26) **call_expression** `CDC::FromHandle(lpDrawItemStruct->hDC)`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L26) **init_declarator** `* pDC = CDC::FromHandle(lpDrawItemStruct->hDC)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L28) **binary_expression** `(LONG)(lpDrawItemStruct->itemID) >= 0`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L28) **call_expression** `(LONG)(lpDrawItemStruct->itemID)`
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L28) **if_statement** `if (((LONG)(lpDrawItemStruct->itemID) >= 0) && (lpDrawItemStruct->itemAction & (ODA_DRAWENTIRE \| ODA_SELECT)))`
- [L28–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L28-L29) **binary_expression** `((LONG)(lpDrawItemStruct->itemID) >= 0) && (lpDrawItemStruct->itemAction & (ODA_DRAWENTIRE \| ODA_SELECT))`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L29) **binary_expression** `ODA_DRAWENTIRE \| ODA_SELECT`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L29) **binary_expression** `lpDrawItemStruct->itemAction & (ODA_DRAWENTIRE \| ODA_SELECT)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L31) **call_expression** `GetItemHeight(lpDrawItemStruct->itemID)`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L31) **init_declarator** `cyItem = GetItemHeight(lpDrawItemStruct->itemID)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **binary_expression** `!IsWindowEnabled() \|\| !IsEnabled(lpDrawItemStruct->itemID)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **call_expression** `IsEnabled(lpDrawItemStruct->itemID)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **call_expression** `IsWindowEnabled()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **init_declarator** `fDisabled = !IsWindowEnabled() \|\| !IsEnabled(lpDrawItemStruct->itemID)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **unary_expression** `!IsEnabled(lpDrawItemStruct->itemID)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32) **unary_expression** `!IsWindowEnabled()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L34) **binary_expression** `m_cyText == 0`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L34) **if_statement** `if (m_cyText == 0)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L35) **binary_expression** `cyItem >= CalcMinimumItemHeight()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L35) **call_expression** `CalcMinimumItemHeight()`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L35) **call_expression** `VERIFY(cyItem >= CalcMinimumItemHeight())`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L38) **call_expression** `GetText(lpDrawItemStruct->itemID, strText)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L40) **call_expression** `GetCheck ( lpDrawItemStruct->itemID )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L40) **init_declarator** `bCheck = GetCheck ( lpDrawItemStruct->itemID )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L41) **if_statement** `if ( bCheck )`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L43-L44) **conditional_expression** `fDisabled ? RGB(0x80, 0x80, 0x80) : RGB(0xC0, 0xC0, 0xC0)`
- [L43–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L43-L44) **init_declarator** `newTextColor = fDisabled ? RGB(0x80, 0x80, 0x80) : RGB(0xC0, 0xC0, 0xC0)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L44) **call_expression** `RGB(0x80, 0x80, 0x80)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L44) **call_expression** `RGB(0xC0, 0xC0, 0xC0)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L45) **call_expression** `pDC->SetTextColor(newTextColor)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L45) **init_declarator** `oldTextColor = pDC->SetTextColor(newTextColor)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L47) **call_expression** `GetSysColor(COLOR_WINDOW)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L47) **init_declarator** `newBkColor = GetSysColor(COLOR_WINDOW)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L48) **call_expression** `pDC->SetBkColor(newBkColor)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L48) **init_declarator** `oldBkColor = pDC->SetBkColor(newBkColor)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L50) **binary_expression** `newTextColor == newBkColor`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L50) **if_statement** `if (newTextColor == newBkColor)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L51) **assignment_expression** `newTextColor = RGB(0xC0, 0xC0, 0xC0)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L51) **call_expression** `RGB(0xC0, 0xC0, 0xC0)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L53) **binary_expression** `!fDisabled && ((lpDrawItemStruct->itemState & ODS_SELECTED) != 0)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L53) **binary_expression** `(lpDrawItemStruct->itemState & ODS_SELECTED) != 0`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L53) **binary_expression** `lpDrawItemStruct->itemState & ODS_SELECTED`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L53) **if_statement** `if (!fDisabled && ((lpDrawItemStruct->itemState & ODS_SELECTED) != 0))`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L53) **unary_expression** `!fDisabled`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L55) **call_expression** `GetSysColor(COLOR_HIGHLIGHTTEXT)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L55) **call_expression** `pDC->SetTextColor(GetSysColor(COLOR_HIGHLIGHTTEXT))`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L56) **call_expression** `RGB(0x80, 0x80, 0x80)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L56) **call_expression** `pDC->SetBkColor(RGB(0x80, 0x80, 0x80))`
- [L59–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L59-L61) **call_expression** `pDC->ExtTextOut(lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.top + max(0, (cyItem - m_cyText) / 2), ETO_OPAQUE, &(lpDrawItemStruct->rcItem), strText, (int)strText.GetLength(), NULL)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L60) **binary_expression** `(cyItem - m_cyText) / 2`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L60) **binary_expression** `cyItem - m_cyText`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L60) **binary_expression** `lpDrawItemStruct->rcItem.top + max(0, (cyItem - m_cyText) / 2)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L60) **call_expression** `max(0, (cyItem - m_cyText) / 2)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L61) **call_expression** `strText.GetLength()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L61) **cast_expression** `(int)strText.GetLength()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L63) **binary_expression** `( lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom ) / 2`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L63) **binary_expression** `lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L63) **call_expression** `pDC->MoveTo ( lpDrawItemStruct->rcItem.left, ( lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom ) / 2 )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L64) **binary_expression** `( lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom ) / 2`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L64) **binary_expression** `lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L64) **call_expression** `pDC->LineTo ( lpDrawItemStruct->rcItem.right, ( lpDrawItemStruct->rcItem.top + lpDrawItemStruct->rcItem.bottom ) / 2 )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L66) **call_expression** `pDC->SetTextColor(oldTextColor)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L67) **call_expression** `pDC->SetBkColor(oldBkColor)`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L71-L72) **conditional_expression** `fDisabled ? RGB(0x80, 0x80, 0x80) : GetSysColor(COLOR_WINDOWTEXT)`
- [L71–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L71-L72) **init_declarator** `newTextColor = fDisabled ? RGB(0x80, 0x80, 0x80) : GetSysColor(COLOR_WINDOWTEXT)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L72) **call_expression** `GetSysColor(COLOR_WINDOWTEXT)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L72) **call_expression** `RGB(0x80, 0x80, 0x80)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L73) **call_expression** `pDC->SetTextColor(newTextColor)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L73) **init_declarator** `oldTextColor = pDC->SetTextColor(newTextColor)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L75) **call_expression** `GetSysColor(COLOR_WINDOW)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L75) **init_declarator** `newBkColor = GetSysColor(COLOR_WINDOW)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L76) **call_expression** `pDC->SetBkColor(newBkColor)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L76) **init_declarator** `oldBkColor = pDC->SetBkColor(newBkColor)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L78) **binary_expression** `newTextColor == newBkColor`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L78) **if_statement** `if (newTextColor == newBkColor)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L79) **assignment_expression** `newTextColor = RGB(0xC0, 0xC0, 0xC0)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L79) **call_expression** `RGB(0xC0, 0xC0, 0xC0)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L81) **binary_expression** `!fDisabled && ((lpDrawItemStruct->itemState & ODS_SELECTED) != 0)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L81) **binary_expression** `(lpDrawItemStruct->itemState & ODS_SELECTED) != 0`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L81) **binary_expression** `lpDrawItemStruct->itemState & ODS_SELECTED`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L81) **if_statement** `if (!fDisabled && ((lpDrawItemStruct->itemState & ODS_SELECTED) != 0))`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L81) **unary_expression** `!fDisabled`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L83) **call_expression** `GetSysColor(COLOR_HIGHLIGHTTEXT)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L83) **call_expression** `pDC->SetTextColor(GetSysColor(COLOR_HIGHLIGHTTEXT))`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L84) **call_expression** `RGB(0x80, 0x80, 0x80)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L84) **call_expression** `pDC->SetBkColor(RGB(0x80, 0x80, 0x80))`
- [L87–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L87-L89) **call_expression** `pDC->ExtTextOut(lpDrawItemStruct->rcItem.left, lpDrawItemStruct->rcItem.top + max(0, (cyItem - m_cyText) / 2), ETO_OPAQUE, &(lpDrawItemStruct->rcItem), strText, (int)strText.GetLength(), NULL)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L88) **binary_expression** `(cyItem - m_cyText) / 2`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L88) **binary_expression** `cyItem - m_cyText`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L88) **binary_expression** `lpDrawItemStruct->rcItem.top + max(0, (cyItem - m_cyText) / 2)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L88) **call_expression** `max(0, (cyItem - m_cyText) / 2)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L89) **call_expression** `strText.GetLength()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L89) **cast_expression** `(int)strText.GetLength()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L92) **call_expression** `pDC->SetTextColor(oldTextColor)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L93) **call_expression** `pDC->SetBkColor(oldBkColor)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L97) **binary_expression** `(lpDrawItemStruct->itemAction & ODA_FOCUS) != 0`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L97) **binary_expression** `lpDrawItemStruct->itemAction & ODA_FOCUS`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L97) **if_statement** `if ((lpDrawItemStruct->itemAction & ODA_FOCUS) != 0)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L98) **call_expression** `pDC->DrawFocusRect(&(lpDrawItemStruct->rcItem))`

## Global, member initializer and inline expression evidence
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L8) **call_expression** `BEGIN_MESSAGE_MAP(CCheckListBoxLog, CCheckListBox)`
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L9) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L8)
- [`CalcMinimumItemHeight`](../../symbols/88.md#sym-882affa0498b06fceedede879ef81d6c1f5163ec): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L35)
- [`DrawFocusRect`](../../symbols/42.md#sym-4267b5f1e80304edbafd122863a982e2f3991c69): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L98)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L9)
- [`ExtTextOut`](../../symbols/30.md#sym-3036c4228c51560a95087ea4f88dd4cd6a8079ee): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L59), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L87)
- [`FromHandle`](../../symbols/28.md#sym-28b0e84cc1e8376d9986e7d34b6e0bf455906c3b): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L26)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L40)
- [`GetItemHeight`](../../symbols/01.md#sym-011d02d12df6fc8ee8ff8abdc2580b29d2c5d10c): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L31)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L61), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L89)
- [`GetStyle`](../../symbols/5b.md#sym-5b3c9ae33da26980d46fd6a8ec01123937e5d08d): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L23)
- [`GetSysColor`](../../symbols/08.md#sym-086c0232928f6ffe608babae68f89709b3d1ea2c): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L47), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L55), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L72), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L75), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L83)
- [`GetText`](../../symbols/a3.md#sym-a36b718251e9668cc101169a59d445818fe9dd81): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L38)
- [`IsEnabled`](../../symbols/ed.md#sym-ed7e1f1675e449cad9ed7512cd70dc3aae15cb18): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32)
- [`IsWindowEnabled`](../../symbols/26.md#sym-262ac5b85b100404f6912a8eedaa9d1576b05920): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L32)
- [`LONG`](../../symbols/a4.md#sym-a4ab30ac59152c7cdac425098a0e91bddb57dee0): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L28)
- [`LineTo`](../../symbols/37.md#sym-3723de4703fa66a6b554bf15c8f0ff535f55c2ef): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L64)
- [`MoveTo`](../../symbols/74.md#sym-745bfd1b152782554986288d877b04302f0294cf): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L63)
- [`RGB`](../../symbols/df.md#sym-df447551b3bb65ff6caf663b288904709cbe550e): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L44), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L51), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L56), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L72), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L79), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L84)
- [`SetBkColor`](../../symbols/42.md#sym-42b976a949fae98600db82db15f7122f898efa2d): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L48), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L56), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L67), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L76), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L84), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L93)
- [`SetTextColor`](../../symbols/5c.md#sym-5cfe04ca3c9cfc2f93b6ed6fe29af49d7e630c53): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L45), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L55), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L66), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L73), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L83), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L92)
- [`VERIFY`](../../symbols/af.md#sym-af5d1b291aa8b710775487860c09c6ea29ddfcca): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L35)
- [`max`](../../symbols/07.md#sym-0706025b2bbcec1ed8d64822f4eccd96314938d0): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L60), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L88)

## Lexical fallback (review macro or parser coverage)
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/CheckListBoxLog.cpp#L69) `else`
