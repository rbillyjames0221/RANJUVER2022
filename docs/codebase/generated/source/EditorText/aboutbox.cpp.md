# RanSource/EditorText/aboutbox.cpp

Source: [RanSource/EditorText/aboutbox.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp)

- Encoding: `utf-8-sig`; lines: 223
- Parsed function definitions: 9; syntax errors: 0
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L15) `resource.h` — relative-exact: [RanSource/EditorText/resource.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/resource.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L16) `aboutbox.h` — relative-exact: [RanSource/EditorText/aboutbox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L17) `dos.h` — external/unresolved
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L18) `direct.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L21–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L21-L22) **preproc_def** `#define new DEBUG_NEW`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L71) **struct_specifier** `_diskfree_t`
- [L147–148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L147-L148) **preproc_def** `#define CY_SHADOW 4`
- [L148–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L148-L149) **preproc_def** `#define CX_SHADOW 4`

## Conditional compilation and directives
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L20) `#ifdef _DEBUG`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L21) `#define new DEBUG_NEW`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L22) `#endif`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L147) `#define CY_SHADOW 4`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L148) `#define CX_SHADOW 4`

## Function list
- [L32–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L32-L38) `CAboutBox::CAboutBox(CWnd* pParent /*=NULL*/) : CDialog(CAboutBox::IDD, pParent)` → [`CAboutBox`](../../symbols/16.md#sym-169703198b4a827602a198a318f3da86345240aa)
- [L40–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L40-L46) `void CAboutBox::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L51–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L51-L86) `BOOL CAboutBox::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L96–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L96-L102) `void CSplashWnd::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L104–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L104-L117) `BOOL CSplashWnd::Create(CWnd* pParent)` → [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064)
- [L119–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L119-L129) `BOOL CSplashWnd::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L150–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L150-L159) `void CBigIcon::SizeToContent()` → [`SizeToContent`](../../symbols/94.md#sym-94c3e05e762fea23888d2e5a7e3aadb5b81922f1)
- [L161–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L161-L216) `void CBigIcon::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)` → [`DrawItem`](../../symbols/eb.md#sym-eb345a9a30fe25f862469b553e8b63baa84b7310)
- [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L218-L221) `BOOL CBigIcon::OnEraseBkgnd(CDC*)` → [`OnEraseBkgnd`](../../symbols/0a.md#sym-0a4ee2cb6d8e4b0483b64987acc283572df828b1)

### CAboutBox::CAboutBox — [L32–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L32-L38)

`CAboutBox::CAboutBox(CWnd* pParent /*=NULL*/) : CDialog(CAboutBox::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CAboutBox::DoDataExchange — [L40–46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L40-L46)

`void CAboutBox::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L42) **call_expression** `CDialog::DoDataExchange(pDX)`

### CAboutBox::OnInitDialog — [L51–86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L51-L86)

`BOOL CAboutBox::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L53) **call_expression** `CDialog::OnInitDialog()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L56) **call_expression** `m_icon.SubclassDlgItem(IDC_BIGICON, this)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L57) **call_expression** `m_icon.SizeToContent()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L61) **call_expression** `strFmt.LoadString(IDS_PHYSICAL_MEM)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L64) **assignment_expression** `MemStat.dwLength = sizeof(MEMORYSTATUS)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L64) **sizeof_expression** `sizeof(MEMORYSTATUS)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L65) **call_expression** `GlobalMemoryStatus(&MemStat)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L66) **binary_expression** `MemStat.dwTotalPhys / 1024L`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L66) **call_expression** `str.GetBuffer(80)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L66) **call_expression** `wsprintf(str.GetBuffer(80), strFmt, MemStat.dwTotalPhys / 1024L)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L67) **call_expression** `str.ReleaseBuffer()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L68) **call_expression** `SetDlgItemText(IDC_PHYSICAL_MEM, str)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72) **binary_expression** `_getdiskfree(_getdrive(), &diskfree) == 0`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72) **call_expression** `_getdiskfree(_getdrive(), &diskfree)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72) **call_expression** `_getdrive()`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72) **if_statement** `if (_getdiskfree(_getdrive(), &diskfree) == 0)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L74) **call_expression** `strFmt.LoadString(IDS_DISK_SPACE)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L75) **call_expression** `str.GetBuffer(80)`
- [L75–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L75-L78) **call_expression** `wsprintf(str.GetBuffer(80), strFmt, (DWORD)diskfree.avail_clusters * (DWORD)diskfree.sectors_per_cluster * (DWORD)diskfree.bytes_per_sector / (DWORD)1024L)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L76) **cast_expression** `(DWORD)diskfree.avail_clusters`
- [L76–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L76-L77) **binary_expression** `(DWORD)diskfree.avail_clusters * (DWORD)diskfree.sectors_per_cluster`
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L76-L78) **binary_expression** `(DWORD)diskfree.avail_clusters * (DWORD)diskfree.sectors_per_cluster * (DWORD)diskfree.bytes_per_sector`
- [L76–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L76-L78) **binary_expression** `(DWORD)diskfree.avail_clusters * (DWORD)diskfree.sectors_per_cluster * (DWORD)diskfree.bytes_per_sector / (DWORD)1024L`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L77) **cast_expression** `(DWORD)diskfree.sectors_per_cluster`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L78) **cast_expression** `(DWORD)1024L`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L78) **cast_expression** `(DWORD)diskfree.bytes_per_sector`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L79) **call_expression** `str.ReleaseBuffer()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L82) **call_expression** `str.LoadString(IDS_DISK_SPACE_UNAVAIL)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L83) **call_expression** `SetDlgItemText(IDC_DISK_SPACE, str)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L85) **return_statement** `return TRUE;`

### CSplashWnd::DoDataExchange — [L96–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L96-L102)

`void CSplashWnd::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L98) **call_expression** `CDialog::DoDataExchange(pDX)`

### CSplashWnd::Create — [L104–117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L104-L117)

`BOOL CSplashWnd::Create(CWnd* pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L110) **call_expression** `CDialog::Create(CSplashWnd::IDD, pParent)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L110) **if_statement** `if (!CDialog::Create(CSplashWnd::IDD, pParent))`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L110) **unary_expression** `!CDialog::Create(CSplashWnd::IDD, pParent)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L112) **call_expression** `TRACE0("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L113) **return_statement** `return FALSE;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L116) **return_statement** `return TRUE;`

### CSplashWnd::OnInitDialog — [L119–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L119-L129)

`BOOL CSplashWnd::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L121) **call_expression** `CDialog::OnInitDialog()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L122) **call_expression** `CenterWindow()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L125) **call_expression** `m_icon.SubclassDlgItem(IDC_BIGICON, this)`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L126) **call_expression** `m_icon.SizeToContent()`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L128) **return_statement** `return TRUE;`

### CBigIcon::SizeToContent — [L150–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L150-L159)

`void CBigIcon::SizeToContent()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L153) **call_expression** `::GetSystemMetrics(SM_CXICON)`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L153) **init_declarator** `cxIcon = ::GetSystemMetrics(SM_CXICON)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L154) **call_expression** `::GetSystemMetrics(SM_CYICON)`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L154) **init_declarator** `cyIcon = ::GetSystemMetrics(SM_CYICON)`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cxIcon*2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cxIcon*2 + CX_SHADOW`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cxIcon*2 + CX_SHADOW + 4`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cyIcon*2`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cyIcon*2 + CY_SHADOW`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157) **binary_expression** `cyIcon*2 + CY_SHADOW + 4`
- [L157–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157-L158) **call_expression** `SetWindowPos(NULL, 0, 0, cxIcon*2 + CX_SHADOW + 4, cyIcon*2 + CY_SHADOW + 4, SWP_NOACTIVATE\|SWP_NOMOVE\|SWP_NOZORDER)`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L158) **binary_expression** `SWP_NOACTIVATE\|SWP_NOMOVE`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L158) **binary_expression** `SWP_NOACTIVATE\|SWP_NOMOVE\|SWP_NOZORDER`

### CBigIcon::DrawItem — [L161–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L161-L216)

`void CBigIcon::DrawItem(LPDRAWITEMSTRUCT lpDrawItemStruct)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L163) **call_expression** `CDC::FromHandle(lpDrawItemStruct->hDC)`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L163) **init_declarator** `* pDC = CDC::FromHandle(lpDrawItemStruct->hDC)`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L164) **binary_expression** `pDC != NULL`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L164) **call_expression** `ASSERT(pDC != NULL)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L167) **call_expression** `GetClientRect(rect)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L168) **call_expression** `rect.Width()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L168) **init_declarator** `cxClient = rect.Width()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L169) **call_expression** `rect.Height()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L169) **init_declarator** `cyClient = rect.Height()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L172) **call_expression** `AfxGetApp()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L172) **call_expression** `AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L172) **init_declarator** `hicon = AfxGetApp()->LoadIcon(IDR_MAINFRAME)`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L173) **binary_expression** `hicon == NULL`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L173) **if_statement** `if (hicon == NULL)`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L174) **return_statement** `return;`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L177) **call_expression** `::GetSystemMetrics(SM_CXICON)`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L177) **init_declarator** `cxIcon = ::GetSystemMetrics(SM_CXICON)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L178) **call_expression** `::GetSystemMetrics(SM_CYICON)`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L178) **init_declarator** `cyIcon = ::GetSystemMetrics(SM_CYICON)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L181) **call_expression** `bitmap.CreateCompatibleBitmap(pDC, cxIcon, cyIcon)`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L181) **if_statement** `if (!bitmap.CreateCompatibleBitmap(pDC, cxIcon, cyIcon))`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L181) **unary_expression** `!bitmap.CreateCompatibleBitmap(pDC, cxIcon, cyIcon)`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L182) **return_statement** `return;`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L184) **call_expression** `dcMem.CreateCompatibleDC(pDC)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L184) **if_statement** `if (!dcMem.CreateCompatibleDC(pDC))`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L184) **unary_expression** `!dcMem.CreateCompatibleDC(pDC)`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L185) **return_statement** `return;`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L186) **call_expression** `dcMem.SelectObject(&bitmap)`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L186) **init_declarator** `* pBitmapOld = dcMem.SelectObject(&bitmap)`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L187) **binary_expression** `pBitmapOld == NULL`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L187) **if_statement** `if (pBitmapOld == NULL)`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L188) **return_statement** `return;`
- [L191–192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L191-L192) **call_expression** `dcMem.StretchBlt(0, 0, cxIcon, cyIcon, pDC, 2, 2, cxClient-CX_SHADOW-4, cyClient-CY_SHADOW-4, SRCCOPY)`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L192) **binary_expression** `cxClient-CX_SHADOW`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L192) **binary_expression** `cxClient-CX_SHADOW-4`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L192) **binary_expression** `cyClient-CY_SHADOW`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L192) **binary_expression** `cyClient-CY_SHADOW-4`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L195) **call_expression** `dcMem.DrawIcon(0, 0, hicon)`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L199) **call_expression** `pen.CreateStockObject(BLACK_PEN)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L200) **call_expression** `pDC->SelectObject(&pen)`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L200) **init_declarator** `* pPenOld = pDC->SelectObject(&pen)`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L201) **binary_expression** `cxClient-CX_SHADOW`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L201) **binary_expression** `cyClient-CY_SHADOW`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L201) **call_expression** `pDC->Rectangle(0, 0, cxClient-CX_SHADOW, cyClient-CY_SHADOW)`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L202) **if_statement** `if (pPenOld)`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L203) **call_expression** `pDC->SelectObject(pPenOld)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L207) **call_expression** `br.CreateStockObject(DKGRAY_BRUSH)`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L208) **binary_expression** `cxClient-CX_SHADOW`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L208) **call_expression** `rect.SetRect(cxClient-CX_SHADOW, CY_SHADOW, cxClient, cyClient)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L209) **call_expression** `pDC->FillRect(rect, &br)`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L210) **binary_expression** `cyClient-CY_SHADOW`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L210) **call_expression** `rect.SetRect(CX_SHADOW, cyClient-CY_SHADOW, cxClient, cyClient)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L211) **call_expression** `pDC->FillRect(rect, &br)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214) **binary_expression** `cxClient-CX_SHADOW`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214) **binary_expression** `cxClient-CX_SHADOW-4`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214) **binary_expression** `cyClient-CY_SHADOW`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214) **binary_expression** `cyClient-CY_SHADOW-4`
- [L214–215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214-L215) **call_expression** `pDC->StretchBlt(2, 2, cxClient-CX_SHADOW-4, cyClient-CY_SHADOW-4, &dcMem, 0, 0, cxIcon, cyIcon, SRCCOPY)`

### CBigIcon::OnEraseBkgnd — [L218–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L218-L221)

`BOOL CBigIcon::OnEraseBkgnd(CDC*)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L220) **return_statement** `return TRUE;`

## Global, member initializer and inline expression evidence
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L27) **call_expression** `BEGIN_MESSAGE_MAP(CAboutBox, CDialog)`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L30) **call_expression** `END_MESSAGE_MAP()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L91) **call_expression** `BEGIN_MESSAGE_MAP(CSplashWnd, CDialog)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L94) **call_expression** `END_MESSAGE_MAP()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L137) **call_expression** `BEGIN_MESSAGE_MAP(CBigIcon, CButton)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L139) **call_expression** `ON_WM_DRAWITEM()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L140) **call_expression** `ON_WM_ERASEBKGND()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L142) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ASSERT`](../../symbols/a3.md#sym-a3a5eee11eff02ce7d4eb6baf308a0819841a071): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L164)
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L172)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L27), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L91), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L137)
- [`CenterWindow`](../../symbols/7a.md#sym-7a40059b37dc9ec31cee9e9e5d201b4e31f76e54): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L122)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L110)
- [`CreateCompatibleBitmap`](../../symbols/f5.md#sym-f5c4dc4340198bce432c2ff6f9ae948e237e8a5f): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L181)
- [`CreateCompatibleDC`](../../symbols/23.md#sym-23b5b23ac173fb6124a8d363ab25b0ca8542ccae): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L184)
- [`CreateStockObject`](../../symbols/41.md#sym-417ff19cd96bec5c1feee3530d2ef81e3d408b2d): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L199), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L207)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L42), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L98)
- [`DrawIcon`](../../symbols/39.md#sym-39de99edaaf5fe8429dcfdd60f83f283827193ab): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L195)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L30), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L94), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L142)
- [`FillRect`](../../symbols/3e.md#sym-3e6845a88325da068c43c84b9f0ee34991c25134): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L209), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L211)
- [`FromHandle`](../../symbols/28.md#sym-28b0e84cc1e8376d9986e7d34b6e0bf455906c3b): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L163)
- [`GetBuffer`](../../symbols/e1.md#sym-e179077f5b191d92bcc76b1b276ac334f3d44b14): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L66), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L75)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L167)
- [`GetSystemMetrics`](../../symbols/65.md#sym-65bc621d9277c6960c961a2cf0670eb4aa0592c6): [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L153), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L154), [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L177), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L178)
- [`GlobalMemoryStatus`](../../symbols/d7.md#sym-d7dea7a566fcb60f44c53d485c4334de76915a3d): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L65)
- [`Height`](../../symbols/3f.md#sym-3f608b4935ead643d43b2642dc4ec863d170aa1d): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L169)
- [`LoadIcon`](../../symbols/41.md#sym-41a851195f60cc230a8ec1b666636f5fdae0bbf2): [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L172)
- [`LoadString`](../../symbols/ee.md#sym-eebe82bd4a8e023fc8c2c235b6d9cb3a4d82ee4a): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L61), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L74), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L82)
- [`ON_WM_DRAWITEM`](../../symbols/85.md#sym-853d98b8ec1fdec6ea889182213abb20fd6e8a8e): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L139)
- [`ON_WM_ERASEBKGND`](../../symbols/56.md#sym-56be0140ba4703c491af13da966e69d3ef0bc705): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L140)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L53), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L121)
- [`Rectangle`](../../symbols/c1.md#sym-c158695a64adb40952c1cf9fde78b62bd6147f42): [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L201)
- [`ReleaseBuffer`](../../symbols/d4.md#sym-d44bf7ca8a9925d83bd17a5b6f63bca4504a2689): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L67), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L79)
- [`SelectObject`](../../symbols/a1.md#sym-a1febeacddc26412a79f1f9ea7f225f5cf2835f9): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L186), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L200), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L203)
- [`SetDlgItemText`](../../symbols/5e.md#sym-5e5b51d21ed52a25d56448c48e6724ebd2ccaf10): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L68), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L83)
- [`SetRect`](../../symbols/3b.md#sym-3be7f9a80f3b0a7603eeb1b2b46bc8a3caab853e): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L208), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L210)
- [`SetWindowPos`](../../symbols/6a.md#sym-6a363a78b76687678ba719627a0c707cb56d28ac): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L157)
- [`SizeToContent`](../../symbols/94.md#sym-94c3e05e762fea23888d2e5a7e3aadb5b81922f1): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L57), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L126)
- [`StretchBlt`](../../symbols/27.md#sym-2732dbdff721f9eb0aff6515aae83e1764ecfc80): [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L191), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L214)
- [`SubclassDlgItem`](../../symbols/a2.md#sym-a23954243842114e2279cb53f809d554244ed050): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L56), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L125)
- [`TRACE0`](../../symbols/19.md#sym-19a5ae30757f96c766865b8c6576c69d1832412d): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L112)
- [`Width`](../../symbols/a5.md#sym-a58ddf50c5ea5c03802da919dd5953bbf82ebd74): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L168)
- [`_getdiskfree`](../../symbols/16.md#sym-163d23960d1c73460d5e015cd60598b6c86d672b): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72)
- [`_getdrive`](../../symbols/58.md#sym-58f1212a3cb6c7ba953c7c6ca6c39e3f42bf68ec): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L72)
- [`wsprintf`](../../symbols/59.md#sym-591eca90446581ef22f5639ad9c8a6045cf2645e): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L66), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L75)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L32) `CAboutBox::CAboutBox(CWnd* pParent )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L40) `void CAboutBox::DoDataExchange(CDataExchange* pDX)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L81) `else`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L96) `void CSplashWnd::DoDataExchange(CDataExchange* pDX)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L104) `BOOL CSplashWnd::Create(CWnd* pParent)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/aboutbox.cpp#L218) `BOOL CBigIcon::OnEraseBkgnd(CDC*)`
