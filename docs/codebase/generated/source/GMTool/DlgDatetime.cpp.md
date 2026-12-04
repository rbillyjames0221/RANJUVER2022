# RanSource/GMTool/DlgDatetime.cpp

Source: [RanSource/GMTool/DlgDatetime.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp)

- Encoding: `utf-8-sig`; lines: 84
- Parsed function definitions: 7; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L6) `DlgDatetime.h` — relative-exact: [RanSource/GMTool/DlgDatetime.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.h)

## Function list
- [L14–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L14-L20) `CDlgDatetime::CDlgDatetime(CWnd* pParent /*=NULL*/) : CDialog(CDlgDatetime::IDD, pParent) , m_cDateMIN( 1970, 2, 1, 1, 1, 1 ) , m_cDateMAX( 2038, 1, 19, 1, 1, 1 )` → [`CDlgDatetime`](../../symbols/a7.md#sym-a729c792b5b0e8b734591759dabb998caa66b986)
- [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L22-L24) `CDlgDatetime::~CDlgDatetime()` → [`~CDlgDatetime`](../../symbols/39.md#sym-39b22902108aea2da0d1d6a7af60f70d2f1b6998)
- [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L26-L31) `void CDlgDatetime::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L42-L51) `BOOL CDlgDatetime::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L53-L58) `void CDlgDatetime::OnBnClickedButtonCurtime()` → [`OnBnClickedButtonCurtime`](../../symbols/69.md#sym-69082b2f1aed201fdba167518327841eea7156e8)
- [L60–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L60-L79) `void CDlgDatetime::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L81-L84) `void CDlgDatetime::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)

### CDlgDatetime::CDlgDatetime — [L14–20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L14-L20)

`CDlgDatetime::CDlgDatetime(CWnd* pParent /*=NULL*/) : CDialog(CDlgDatetime::IDD, pParent) , m_cDateMIN( 1970, 2, 1, 1, 1, 1 ) , m_cDateMAX( 2038, 1, 19, 1, 1, 1 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgDatetime::~CDlgDatetime — [L22–24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L22-L24)

`CDlgDatetime::~CDlgDatetime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgDatetime::DoDataExchange — [L26–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L26-L31)

`void CDlgDatetime::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L28) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L29) **call_expression** `DDX_Control(pDX, IDC_MONTHCALENDAR, m_cDate)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L30) **call_expression** `DDX_Control(pDX, IDC_DATETIMEPICKER, m_cTime)`

### CDlgDatetime::OnInitDialog — [L42–51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L42-L51)

`BOOL CDlgDatetime::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L44) **call_expression** `CDialog::OnInitDialog()`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L46) **call_expression** `m_cDate.SetRange( &m_cDateMIN, &m_cDateMAX )`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L47) **call_expression** `m_cDate.SetCurSel( m_ccTIME )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L48) **call_expression** `m_cTime.SetTime( &m_ccTIME )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L50) **return_statement** `return TRUE;`

### CDlgDatetime::OnBnClickedButtonCurtime — [L53–58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L53-L58)

`void CDlgDatetime::OnBnClickedButtonCurtime()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L55) **assignment_expression** `m_ccTIME = CTime::GetCurrentTime()`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L55) **call_expression** `CTime::GetCurrentTime()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L56) **call_expression** `m_cDate.SetCurSel( m_ccTIME )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L57) **call_expression** `m_cTime.SetTime( &m_ccTIME )`

### CDlgDatetime::OnBnClickedOk — [L60–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L60-L79)

`void CDlgDatetime::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L66) **call_expression** `m_cDate.GetCurSel( &sDATE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L67) **call_expression** `m_cTime.GetTime( &sTIME )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L69) **assignment_expression** `sDATETIME.wYear = sDATE.wYear`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L70) **assignment_expression** `sDATETIME.wMonth = sDATE.wMonth`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L71) **assignment_expression** `sDATETIME.wDay = sDATE.wDay`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L72) **assignment_expression** `sDATETIME.wHour = sTIME.wHour`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L73) **assignment_expression** `sDATETIME.wMinute = sTIME.wMinute`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L74) **assignment_expression** `sDATETIME.wSecond = sTIME.wSecond`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L76) **assignment_expression** `m_ccTIME = sDATETIME`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L78) **call_expression** `CDialog::OnOK()`

### CDlgDatetime::OnBnClickedCancel — [L81–84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L81-L84)

`void CDlgDatetime::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L83) **call_expression** `CDialog::OnCancel()`

## Global, member initializer and inline expression evidence
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L12) **call_expression** `IMPLEMENT_DYNAMIC(CDlgDatetime, CDialog)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L34) **call_expression** `BEGIN_MESSAGE_MAP(CDlgDatetime, CDialog)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L35) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CURTIME, OnBnClickedButtonCurtime)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L36) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L37) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L38) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L34)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L29), [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L30)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L28)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L38)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L66)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L55)
- [`GetTime`](../../symbols/95.md#sym-95a4b66ee9ef2bdb4ce87d311f9c7b7401d4056f): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L67)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L12)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L35), [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L36), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L37)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L83)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L44)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L78)
- [`SetCurSel`](../../symbols/e6.md#sym-e6e0dce8d67e674ebdec92eb17f2c56738706126): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L47), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L56)
- [`SetRange`](../../symbols/f0.md#sym-f038bac34a1da408d6b1c55f941520f09dbf3c10): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L46)
- [`SetTime`](../../symbols/c8.md#sym-c861da715e5e6132e3ae93ce87a9926d6f068980): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L48), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L57)

## Lexical fallback (review macro or parser coverage)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L14) `CDlgDatetime::CDlgDatetime(CWnd* pParent )`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.cpp#L26) `void CDlgDatetime::DoDataExchange(CDataExchange* pDX)`
