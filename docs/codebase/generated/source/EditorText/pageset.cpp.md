# RanSource/EditorText/pageset.cpp

Source: [RanSource/EditorText/pageset.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp)

- Encoding: `utf-8-sig`; lines: 142
- Parsed function definitions: 8; syntax errors: 5
- Project membership: [RanSource/EditorText/EditorText.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorText/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/stdafx.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L13) `EditorText.h` — relative-exact: [RanSource/EditorText/EditorText.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/EditorText.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L14) `malloc.h` — external/unresolved

## Types, fields, declarations, enumerators and macros
- [L17–18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L17-L18) **preproc_def** `#define new DEBUG_NEW`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L109) **declaration** `static TCHAR BASED_CODE szPageSetup[] = _T("<string>");`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L110) **declaration** `static TCHAR BASED_CODE szHeader[] = _T("<string>");`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L111) **declaration** `static TCHAR BASED_CODE szFooter[] = _T("<string>");`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L112) **declaration** `static TCHAR BASED_CODE szHeaderTime[] = _T("<string>");`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L113) **declaration** `static TCHAR BASED_CODE szFooterTime[] = _T("<string>");`

## Conditional compilation and directives
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L16) `#ifdef _DEBUG`
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L17) `#define new DEBUG_NEW`
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L18) `#endif`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L83) `#ifdef _UNICODE`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L88) `#else`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L90) `#endif`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L98) `#ifdef _UNICODE`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L103) `#else`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L105) `#endif`

## Function list
- [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L25-L32) `CPageSetupDlg::CPageSetupDlg(CWnd* pParent /*=NULL*/) : CDialog(CPageSetupDlg::IDD, pParent)` → [`CPageSetupDlg`](../../symbols/58.md#sym-581719ad20bd67ee98b8c5942bc2b3857663d027)
- [L34–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L34-L43) `void CPageSetupDlg::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L53–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L53-L62) `static void Replace(CString& strModify, LPCTSTR pszWhat, LPCTSTR pszWith) // replace pszWhat with pwzWith in string strModify` → [`Replace`](../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46)
- [L64–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L64-L76) `void CPageSetupDlg::FormatFilePage(CString& strFormat, LPCTSTR pszFileName, UINT nPage)` → [`FormatFilePage`](../../symbols/5c.md#sym-5c4b54879837df00fb327f8755e49a0a9098ce87)
- [L78–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L78-L91) `void CPageSetupDlg::FormatHeader(CString& strHeader, CTime& time, LPCTSTR pszFileName, UINT nPage)` → [`FormatHeader`](../../symbols/10.md#sym-107175efb3471542eccd0e05a328eebf0cf79648)
- [L93–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L93-L106) `void CPageSetupDlg::FormatFooter(CString& strFooter, CTime& time, LPCTSTR pszFileName, UINT nPage)` → [`FormatFooter`](../../symbols/14.md#sym-14acb2db2aaa114d50b421903418c75ef63076f3)
- [L115–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L115-L127) `void CPageSetupDlg::Initialize()` → [`Initialize`](../../symbols/a4.md#sym-a459dff3012da591453989e5860a6fd825f63ce3)
- [L129–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L129-L139) `void CPageSetupDlg::Terminate()` → [`Terminate`](../../symbols/77.md#sym-77517bd07ed49be0dde5e9aa42b90f66aa74f959)

### CPageSetupDlg::CPageSetupDlg — [L25–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L25-L32)

`CPageSetupDlg::CPageSetupDlg(CWnd* pParent /*=NULL*/) : CDialog(CPageSetupDlg::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L29) **assignment_expression** `m_iFooterTime = -1`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L30) **assignment_expression** `m_iHeaderTime = -1`

### CPageSetupDlg::DoDataExchange — [L34–43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L34-L43)

`void CPageSetupDlg::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L36) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L38) **call_expression** `DDX_Text(pDX, IDC_FOOTER, m_strFooter)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L39) **call_expression** `DDX_Text(pDX, IDC_HEADER, m_strHeader)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L40) **call_expression** `DDX_Radio(pDX, IDC_FOOTER_FILE, m_iFooterTime)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L41) **call_expression** `DDX_Radio(pDX, IDC_HEADER_FILE, m_iHeaderTime)`

### Replace — [L53–62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L53-L62)

`static void Replace(CString& strModify, LPCTSTR pszWhat, LPCTSTR pszWith) // replace pszWhat with pwzWith in string strModify`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L57) **assignment_expression** `i = strModify.Find(pszWhat)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L57) **binary_expression** `(i = strModify.Find(pszWhat)) >= 0`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L57) **call_expression** `strModify.Find(pszWhat)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L57) **if_statement** `if ((i = strModify.Find(pszWhat)) >= 0)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L59) **binary_expression** `strModify.Left(i) + pszWith`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L59) **call_expression** `strModify.Left(i)`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L59-L60) **assignment_expression** `strModify = strModify.Left(i) + pszWith + strModify.Mid(i+lstrlen(pszWhat))`
- [L59–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L59-L60) **binary_expression** `strModify.Left(i) + pszWith + strModify.Mid(i+lstrlen(pszWhat))`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L60) **binary_expression** `i+lstrlen(pszWhat)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L60) **call_expression** `lstrlen(pszWhat)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L60) **call_expression** `strModify.Mid(i+lstrlen(pszWhat))`

### CPageSetupDlg::FormatFilePage — [L64–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L64-L76)

`void CPageSetupDlg::FormatFilePage(CString& strFormat, LPCTSTR pszFileName, UINT nPage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L68) **call_expression** `_T("<string>")`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L68) **call_expression** `wsprintf(sz, _T("<string>"), nPage)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L69) **call_expression** `::Replace(strFormat, _T("<string>"), sz)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L69) **call_expression** `_T("<string>")`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L70) **binary_expression** `pszFileName == NULL`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L70) **if_statement** `if (pszFileName == NULL)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L72) **assignment_expression** `pszFileName = sz`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L73) **assignment_expression** `sz[0] = 0`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L75) **call_expression** `::Replace(strFormat, _T("<string>"), pszFileName)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L75) **call_expression** `_T("<string>")`

### CPageSetupDlg::FormatHeader — [L78–91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L78-L91)

`void CPageSetupDlg::FormatHeader(CString& strHeader, CTime& time, LPCTSTR pszFileName, UINT nPage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L81) **init_declarator** `strFormat = m_strHeader`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L82) **call_expression** `FormatFilePage(strFormat, pszFileName, nPage)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L84) **call_expression** `strFormat.GetLength()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L84) **init_declarator** `nLen = strFormat.GetLength()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L85) **binary_expression** `nLen+1`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L85) **call_expression** `_alloca(nLen+1)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L85) **cast_expression** `(char*)_alloca(nLen+1)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L85) **init_declarator** `*pszFormat = (char*)_alloca(nLen+1)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L86) **binary_expression** `nLen+1`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L86) **call_expression** `wcstombs(pszFormat, strFormat, nLen+1)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L87) **assignment_expression** `strHeader = time.Format(pszFormat)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L87) **call_expression** `time.Format(pszFormat)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L89) **assignment_expression** `strHeader = time.Format(strFormat)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L89) **call_expression** `time.Format(strFormat)`

### CPageSetupDlg::FormatFooter — [L93–106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L93-L106)

`void CPageSetupDlg::FormatFooter(CString& strFooter, CTime& time, LPCTSTR pszFileName, UINT nPage)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L96) **init_declarator** `strFormat = m_strFooter`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L97) **call_expression** `FormatFilePage(strFormat, pszFileName, nPage)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L99) **call_expression** `strFormat.GetLength()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L99) **init_declarator** `nLen = strFormat.GetLength()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L100) **binary_expression** `nLen+1`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L100) **call_expression** `_alloca(nLen+1)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L100) **cast_expression** `(char*)_alloca(nLen+1)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L100) **init_declarator** `*pszFormat = (char*)_alloca(nLen+1)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L101) **binary_expression** `nLen+1`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L101) **call_expression** `wcstombs(pszFormat, strFormat, nLen+1)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L102) **assignment_expression** `strFooter = time.Format(pszFormat)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L102) **call_expression** `time.Format(pszFormat)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L104) **assignment_expression** `strFooter = time.Format(strFormat)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L104) **call_expression** `time.Format(strFormat)`

### CPageSetupDlg::Initialize — [L115–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L115-L127)

`void CPageSetupDlg::Initialize()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L117) **call_expression** `AfxGetApp()`
- [L117–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L117-L118) **assignment_expression** `m_strHeader = AfxGetApp()->GetProfileString(szPageSetup, szHeader, _T("<string>"))`
- [L117–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L117-L118) **call_expression** `AfxGetApp()->GetProfileString(szPageSetup, szHeader, _T("<string>"))`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L118) **call_expression** `_T("<string>")`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L119) **call_expression** `AfxGetApp()`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L119-L120) **assignment_expression** `m_strFooter = AfxGetApp()->GetProfileString(szPageSetup, szFooter, _T("<string>"))`
- [L119–120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L119-L120) **call_expression** `AfxGetApp()->GetProfileString(szPageSetup, szFooter, _T("<string>"))`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L120) **call_expression** `_T("<string>")`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L121) **assignment_expression** `m_iHeaderTime = AfxGetApp()->GetProfileInt(szPageSetup, szHeaderTime, 0)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L121) **call_expression** `AfxGetApp()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L121) **call_expression** `AfxGetApp()->GetProfileInt(szPageSetup, szHeaderTime, 0)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L122) **assignment_expression** `m_iFooterTime = AfxGetApp()->GetProfileInt(szPageSetup, szFooterTime, 0)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L122) **call_expression** `AfxGetApp()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L122) **call_expression** `AfxGetApp()->GetProfileInt(szPageSetup, szFooterTime, 0)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L123) **assignment_expression** `m_strHeaderOld = m_strHeader`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L124) **assignment_expression** `m_strFooterOld = m_strFooter`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L125) **assignment_expression** `m_iHeaderTimeOld = m_iHeaderTime`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L126) **assignment_expression** `m_iFooterTimeOld = m_iFooterTime`

### CPageSetupDlg::Terminate — [L129–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L129-L139)

`void CPageSetupDlg::Terminate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L131) **binary_expression** `m_strHeader != m_strHeaderOld`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L131) **if_statement** `if (m_strHeader != m_strHeaderOld)`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L132) **call_expression** `AfxGetApp()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L132) **call_expression** `AfxGetApp()->WriteProfileString(szPageSetup, szHeader, m_strHeader)`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L133) **binary_expression** `m_strFooter != m_strFooterOld`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L133) **if_statement** `if (m_strFooter != m_strFooterOld)`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L134) **call_expression** `AfxGetApp()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L134) **call_expression** `AfxGetApp()->WriteProfileString(szPageSetup, szFooter, m_strFooter)`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L135) **binary_expression** `m_iHeaderTime != m_iHeaderTimeOld`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L135) **if_statement** `if (m_iHeaderTime != m_iHeaderTimeOld)`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L136) **call_expression** `AfxGetApp()`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L136) **call_expression** `AfxGetApp()->WriteProfileInt(szPageSetup, szHeaderTime, m_iHeaderTime)`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L137) **binary_expression** `m_iFooterTime != m_iFooterTimeOld`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L137) **if_statement** `if (m_iFooterTime != m_iFooterTimeOld)`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L138) **call_expression** `AfxGetApp()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L138) **call_expression** `AfxGetApp()->WriteProfileInt(szPageSetup, szFooterTime, m_iFooterTime)`

## Global, member initializer and inline expression evidence
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L23) **call_expression** `IMPLEMENT_DYNAMIC(CPageSetupDlg, CDialog)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L45) **call_expression** `BEGIN_MESSAGE_MAP(CPageSetupDlg, CDialog)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L48) **call_expression** `END_MESSAGE_MAP()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L109) **call_expression** `_T("<string>")`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L109) **init_declarator** `szPageSetup[] = _T("<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L110) **call_expression** `_T("<string>")`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L110) **init_declarator** `szHeader[] = _T("<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L111) **call_expression** `_T("<string>")`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L111) **init_declarator** `szFooter[] = _T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L112) **call_expression** `_T("<string>")`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L112) **init_declarator** `szHeaderTime[] = _T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L113) **call_expression** `_T("<string>")`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L113) **init_declarator** `szFooterTime[] = _T("<string>")`

## Call-name cross-reference candidates
- [`AfxGetApp`](../../symbols/91.md#sym-917c122b17985a6337da5426aa2aa642e673f82f): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L117), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L119), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L122), [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L132), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L134), [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L138)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L45)
- [`DDX_Radio`](../../symbols/9b.md#sym-9bb5e5700bdd66cb0c50ce316441c406d4f0ae8b): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L41)
- [`DDX_Text`](../../symbols/af.md#sym-afd92e60623e825f8269cbea566cc09cb2561277): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L39)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L36)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L48)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L57)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L87), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L89), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L102), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L104)
- [`FormatFilePage`](../../symbols/5c.md#sym-5c4b54879837df00fb327f8755e49a0a9098ce87): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L82), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L97)
- [`GetLength`](../../symbols/68.md#sym-68b77f879acacd99ac7a7292d7e939ef25056681): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L84), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L99)
- [`GetProfileInt`](../../symbols/51.md#sym-512ed86fb5acf9a7a308f4ef9c0aec5cc71f5acb): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L122)
- [`GetProfileString`](../../symbols/31.md#sym-317c33648c0d60a9d0df5914a0214d93dec7a764): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L117), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L119)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L23)
- [`Left`](../../symbols/8a.md#sym-8ae1c34bd37fad49cc5f8e02da648a78e89c3ed8): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L59)
- [`Mid`](../../symbols/9a.md#sym-9a6af7cd96b7e433741fe9ab5647c15b471e4708): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L60)
- [`Replace`](../../symbols/a7.md#sym-a7cf7b25a703b308887c7f1d100c4326ef20ac46): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L69), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L75)
- [`WriteProfileInt`](../../symbols/1a.md#sym-1a506d5c98db0666cfd6be6d3aaffabb07bbb2f1): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L136), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L138)
- [`WriteProfileString`](../../symbols/f1.md#sym-f1382cc89da51946a3d8d616583f62051032219c): [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L132), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L134)
- [`_T`](../../symbols/1a.md#sym-1aea95bdefd547514cf74236fde9f5c8201440e2): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L69), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L75), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L109), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L113), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L118), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L120)
- [`_alloca`](../../symbols/e2.md#sym-e2372e7e5df7fbf664ae25bd8366bdbee5a452ea): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L85), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L100)
- [`lstrlen`](../../symbols/67.md#sym-679f3a3ee594fefc6be63dcc4f4e867f79c0181d): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L60)
- [`wcstombs`](../../symbols/04.md#sym-045df874d9e3fcb45cf40e0e35ff6ba2e15296b8): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L86), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L101)
- [`wsprintf`](../../symbols/59.md#sym-591eca90446581ef22f5639ad9c8a6045cf2645e): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L68)

## Lexical fallback (review macro or parser coverage)
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L25) `CPageSetupDlg::CPageSetupDlg(CWnd* pParent )`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L34) `void CPageSetupDlg::DoDataExchange(CDataExchange* pDX)`

## Parser issue locations
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L109) ERROR
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L110) ERROR
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L111) ERROR
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L112) ERROR
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorText/pageset.cpp#L113) ERROR
