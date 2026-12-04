# RanSource/GMTool/DlgLockerGoldEdit.cpp

Source: [RanSource/GMTool/DlgLockerGoldEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp)

- Encoding: `utf-8-sig`; lines: 58
- Parsed function definitions: 6; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L6) `DlgLockerGoldEdit.h` — relative-exact: [RanSource/GMTool/DlgLockerGoldEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L14–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L14-L19) `CDlgLockerGoldEdit::CDlgLockerGoldEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgLockerGoldEdit::IDD, pParent) , m_llValue(0)` → [`CDlgLockerGoldEdit`](../../symbols/db.md#sym-db34532b90c8156ad0b57b72beadea470d6cd8b7)
- [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L21-L26) `CDlgLockerGoldEdit::CDlgLockerGoldEdit(LONGLONG llVal, CWnd* pParent /*= NULL*/) : CDialog(CDlgLockerGoldEdit::IDD, pParent) , m_llValue(0)` → [`CDlgLockerGoldEdit`](../../symbols/db.md#sym-db34532b90c8156ad0b57b72beadea470d6cd8b7)
- [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L28-L30) `CDlgLockerGoldEdit::~CDlgLockerGoldEdit()` → [`~CDlgLockerGoldEdit`](../../symbols/ee.md#sym-ee867ebdb5ead8aac298ab438f93ddd56aeab937)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L32-L35) `void CDlgLockerGoldEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L44–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L44-L51) `BOOL CDlgLockerGoldEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L53-L58) `void CDlgLockerGoldEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)

### CDlgLockerGoldEdit::CDlgLockerGoldEdit — [L14–19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L14-L19)

`CDlgLockerGoldEdit::CDlgLockerGoldEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgLockerGoldEdit::IDD, pParent) , m_llValue(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgLockerGoldEdit::CDlgLockerGoldEdit — [L21–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L21-L26)

`CDlgLockerGoldEdit::CDlgLockerGoldEdit(LONGLONG llVal, CWnd* pParent /*= NULL*/) : CDialog(CDlgLockerGoldEdit::IDD, pParent) , m_llValue(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L25) **assignment_expression** `m_llValue = llVal`

### CDlgLockerGoldEdit::~CDlgLockerGoldEdit — [L28–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L28-L30)

`CDlgLockerGoldEdit::~CDlgLockerGoldEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgLockerGoldEdit::DoDataExchange — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L32-L35)

`void CDlgLockerGoldEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L34) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgLockerGoldEdit::OnInitDialog — [L44–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L44-L51)

`BOOL CDlgLockerGoldEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L46) **call_expression** `CDialog::OnInitDialog()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L48) **call_expression** `SetWin_Num_LONGLONG( this, IDC_EDIT_LOCKER_GOLD, m_llValue )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L50) **return_statement** `return TRUE;`

### CDlgLockerGoldEdit::OnBnClickedOk — [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L53-L58)

`void CDlgLockerGoldEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L55) **assignment_expression** `m_llValue = GetWin_Num_LONGLONG( this, IDC_EDIT_LOCKER_GOLD )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L55) **call_expression** `GetWin_Num_LONGLONG( this, IDC_EDIT_LOCKER_GOLD )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L57) **call_expression** `CDialog::OnOK()`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CDlgLockerGoldEdit, CDialog)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CDlgLockerGoldEdit, CDialog)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L39) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L40) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L38)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L34)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L40)
- [`GetWin_Num_LONGLONG`](../../symbols/88.md#sym-88d84cb7ea385b5e2dd5fba416273ca14074adaf): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L55)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L12)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L39)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L46)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L57)
- [`SetWin_Num_LONGLONG`](../../symbols/58.md#sym-587900c0e853c97b6a4590607e7e4ddd287f7859): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L48)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L14) `CDlgLockerGoldEdit::CDlgLockerGoldEdit(CWnd* pParent )`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L21) `CDlgLockerGoldEdit::CDlgLockerGoldEdit(LONGLONG llVal, CWnd* pParent )`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgLockerGoldEdit.cpp#L32) `void CDlgLockerGoldEdit::DoDataExchange(CDataExchange* pDX)`
