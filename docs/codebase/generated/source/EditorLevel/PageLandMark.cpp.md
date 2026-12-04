# RanSource/EditorLevel/PageLandMark.cpp

Source: [RanSource/EditorLevel/PageLandMark.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp)

- Encoding: `utf-8-sig`; lines: 229
- Parsed function definitions: 14; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L6) `PageLandMark.h` — relative-exact: [RanSource/EditorLevel/PageLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L9) `GLLandMark.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLLandMark.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLLandMark.h)

## Function list
- [L15–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L15-L23) `CPageLandMark::CPageLandMark(LOGFONT logfont) : CPropertyPage(CPageLandMark::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL )` → [`CPageLandMark`](../../symbols/3c.md#sym-3c3a3151e5b60e1060020ff094737e61264d310e)
- [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L25-L28) `CPageLandMark::~CPageLandMark()` → [`~CPageLandMark`](../../symbols/e8.md#sym-e8b36a9bacd59cf4ead30765ac63341f9c3ad97c)
- [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L30-L34) `void CPageLandMark::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L48–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L48-L77) `BOOL CPageLandMark::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L79-L83) `void CPageLandMark::DataSet( GLLandMan* pLand )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L85-L88) `void CPageLandMark::ResetEditor()` → [`ResetEditor`](../../symbols/1e.md#sym-1ee4fba86bf4215d8f51b2cb97dd3fb4ab288c9d)
- [L90–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L90-L125) `void CPageLandMark::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L127-L131) `void CPageLandMark::JumpTo( D3DXVECTOR3 vPOS )` → [`JumpTo`](../../symbols/ae.md#sym-ae413c35bdc59364054438a6912ee5b79ef7aee6)
- [L133–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L133-L139) `void CPageLandMark::OnBnClickedButtonNew()` → [`OnBnClickedButtonNew`](../../symbols/9c.md#sym-9cf0e2e8b3a43931b7f8114f2315c27e21e4e7a4)
- [L141–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L141-L154) `void CPageLandMark::OnBnClickedButtonEdit()` → [`OnBnClickedButtonEdit`](../../symbols/8d.md#sym-8daf704dbcc29ed2a7291ae2b092a17e1df1da0b)
- [L156–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L156-L183) `void CPageLandMark::OnBnClickedButtonDelete()` → [`OnBnClickedButtonDelete`](../../symbols/19.md#sym-19d00164f68857582897ad08a32c48374e26e5fa)
- [L185–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L185-L204) `void CPageLandMark::OnBnClickedButtonRebuildname()` → [`OnBnClickedButtonRebuildname`](../../symbols/c7.md#sym-c7a4c08b7b73d5aa12a1979b61703572866407da)
- [L206–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L206-L210) `void CPageLandMark::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L212–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L212-L229) `void CPageLandMark::OnNMDblclkList(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkList`](../../symbols/c0.md#sym-c06f502d56e43ad9c1d39ebcd24f465e3e7aa182)

### CPageLandMark::CPageLandMark — [L15–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L15-L23)

`CPageLandMark::CPageLandMark(LOGFONT logfont) : CPropertyPage(CPageLandMark::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L20) **assignment_expression** `m_bDlgInit = FALSE`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L21) **assignment_expression** `m_pFont = new CFont()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L21) **new_expression** `new CFont()`
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L22) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageLandMark::~CPageLandMark — [L25–28](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L25-L28)

`CPageLandMark::~CPageLandMark()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L27) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageLandMark::DoDataExchange — [L30–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L30-L34)

`void CPageLandMark::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L32) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L33) **call_expression** `DDX_Control(pDX, IDC_LIST, m_List)`

### CPageLandMark::OnInitDialog — [L48–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L48-L77)

`BOOL CPageLandMark::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L50) **call_expression** `CPropertyPage::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L51) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L52) **assignment_expression** `m_bDlgInit = TRUE`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58) **call_expression** `m_List.GetExtendedStyle()`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES \| LVS_EX_CHECKBOXES )`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L59) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L60) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L60) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L62) **init_declarator** `nColumnCount = 3`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L63) **init_declarator** `* szColumnName[nColumnCount] = { "<string>", "<string>", "<string>" }`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L64) **init_declarator** `nColumnWidthPercent[nColumnCount] = { 5, 10, 85 }`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L66) **binary_expression** `i < nColumnCount`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L66) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L66) **init_declarator** `i = 0`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L66) **update_expression** `i++`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L68) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L68) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L68) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L68) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L69) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L70) **assignment_expression** `lvColumn.pszText = szColumnName[i]`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L71) **assignment_expression** `lvColumn.iSubItem = i`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L72) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L72) **binary_expression** `( lnWidth*nColumnWidthPercent[i] ) / 100`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L72) **binary_expression** `lnWidth*nColumnWidthPercent[i]`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L73) **call_expression** `m_List.InsertColumn (i, &lvColumn )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L76) **return_statement** `return TRUE;`

### CPageLandMark::DataSet — [L79–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L79-L83)

`void CPageLandMark::DataSet( GLLandMan* pLand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L81) **assignment_expression** `m_pGLLand = pLand`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L82) **call_expression** `DataShow()`

### CPageLandMark::ResetEditor — [L85–88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L85-L88)

`void CPageLandMark::ResetEditor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L87) **assignment_expression** `m_pGLLand = NULL`

### CPageLandMark::DataShow — [L90–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L90-L125)

`void CPageLandMark::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L92) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L92) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L92) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L93) **call_expression** `m_List.DeleteAllItems()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L95) **if_statement** `if ( !m_pGLLand )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L95) **return_statement** `return;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L95) **unary_expression** `!m_pGLLand`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L98) **init_declarator** `i = 0`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L100) **call_expression** `m_List.SetRedraw( FALSE )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L102) **call_expression** `m_pGLLand->GetLandMarkList()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L102) **init_declarator** `pCur = m_pGLLand->GetLandMarkList()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L103) **while_statement** `while ( pCur )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L105) **call_expression** `m_List.InsertItem( i, "<string>" )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L106) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L107) **call_expression** `m_List.SetItemText( i, 1, szTempChar )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L108) **call_expression** `m_List.SetItemText( i, 2, pCur->m_strMARK.c_str() )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L108) **call_expression** `pCur->m_strMARK.c_str()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L109) **call_expression** `m_List.SetItemData( i, (DWORD_PTR)pCur )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L109) **cast_expression** `(DWORD_PTR)pCur`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L110) **update_expression** `i++`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L112) **assignment_expression** `pCur = pCur->m_pNext`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L115) **call_expression** `m_List.SetRedraw( TRUE )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117) **binary_expression** `m_List.GetItemCount() > 0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117) **binary_expression** `nSelect == -1`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117) **binary_expression** `nSelect == -1 && m_List.GetItemCount() > 0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117) **call_expression** `m_List.GetItemCount()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117) **if_statement** `if ( nSelect == -1 && m_List.GetItemCount() > 0 )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L118) **assignment_expression** `nSelect = 0`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L120) **binary_expression** `nSelect != -1`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L120) **if_statement** `if ( nSelect != -1 )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L122) **call_expression** `m_List.EnsureVisible( nSelect, TRUE )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L123) **call_expression** `m_List.SetItemState( nSelect, LVIS_SELECTED, LVIS_SELECTED )`

### CPageLandMark::JumpTo — [L127–131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L127-L131)

`void CPageLandMark::JumpTo( D3DXVECTOR3 vPOS )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L129) **assignment_expression** `vPOS.y += 10.0f`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L130) **call_expression** `DxViewPort::GetInstance()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L130) **call_expression** `DxViewPort::GetInstance().CameraJump( vPOS )`

### CPageLandMark::OnBnClickedButtonNew — [L133–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L133-L139)

`void CPageLandMark::OnBnClickedButtonNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L135) **if_statement** `if ( !m_pGLLand )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L135) **return_statement** `return;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L135) **unary_expression** `!m_pGLLand`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L137) **if_statement** `if ( m_pSheetTab )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L138) **call_expression** `m_pSheetTab->PageEditLandMark( NULL )`

### CPageLandMark::OnBnClickedButtonEdit — [L141–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L141-L154)

`void CPageLandMark::OnBnClickedButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L143) **if_statement** `if ( !m_pGLLand )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L143) **return_statement** `return;`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L143) **unary_expression** `!m_pGLLand`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L145) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L145) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L145) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L146) **binary_expression** `nSelect == -1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L146) **if_statement** `if( nSelect == -1 )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L146) **return_statement** `return;`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L148) **call_expression** `m_List.GetItemData( nSelect )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L148) **cast_expression** `(PLANDMARK)m_List.GetItemData( nSelect )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L148) **init_declarator** `pLandMark = (PLANDMARK)m_List.GetItemData( nSelect )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L149) **if_statement** `if ( pLandMark )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L151) **if_statement** `if ( m_pSheetTab )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L152) **call_expression** `m_pSheetTab->PageEditLandMark( pLandMark )`

### CPageLandMark::OnBnClickedButtonDelete — [L156–183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L156-L183)

`void CPageLandMark::OnBnClickedButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L158) **if_statement** `if ( !m_pGLLand )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L158) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L158) **unary_expression** `!m_pGLLand`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L160) **init_declarator** `nCHECKED = 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161) **binary_expression** `nItem < m_List.GetItemCount()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161) **call_expression** `m_List.GetItemCount()`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161) **for_statement** `for( int nItem = 0; nItem < m_List.GetItemCount(); nItem++ )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161) **init_declarator** `nItem = 0`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161) **update_expression** `nItem++`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L163) **call_expression** `m_List.GetCheck( nItem )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L163) **init_declarator** `bChecked = m_List.GetCheck( nItem )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L164) **if_statement** `if( bChecked )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L166) **call_expression** `m_List.GetItemData( nItem )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L166) **cast_expression** `(PLANDMARK)m_List.GetItemData( nItem )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L166) **init_declarator** `pLandMark = (PLANDMARK)m_List.GetItemData( nItem )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L167) **if_statement** `if ( pLandMark )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L169) **call_expression** `m_pGLLand->DelLandMark( pLandMark )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L170) **call_expression** `m_pGLLand->BuildLandMarkTree()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L173) **update_expression** `nCHECKED++`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L177) **binary_expression** `nCHECKED == 0`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L177) **if_statement** `if ( nCHECKED == 0 )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L179) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L179) **call_expression** `GetSafeHwnd()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L182) **call_expression** `DataShow()`

### CPageLandMark::OnBnClickedButtonRebuildname — [L185–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L185-L204)

`void CPageLandMark::OnBnClickedButtonRebuildname()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L187) **if_statement** `if ( !m_pGLLand )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L187) **return_statement** `return;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L187) **unary_expression** `!m_pGLLand`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L189) **init_declarator** `nINDEX = 0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L191) **call_expression** `m_pGLLand->GetLandMarkList()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L191) **init_declarator** `pCur = m_pGLLand->GetLandMarkList()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L192) **while_statement** `while ( pCur )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L195) **call_expression** `strTEMP.Format( "<string>", nINDEX )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L196) **assignment_expression** `pCur->m_strMARK = strTEMP.GetString()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L196) **call_expression** `strTEMP.GetString()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L198) **update_expression** `nINDEX++`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L200) **assignment_expression** `pCur = pCur->m_pNext`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L203) **call_expression** `DataShow()`

### CPageLandMark::OnBnClickedButtonSave — [L206–210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L206-L210)

`void CPageLandMark::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L208) **if_statement** `if ( m_pSheetTab )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L209) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_MAIN )`

### CPageLandMark::OnNMDblclkList — [L212–229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L212-L229)

`void CPageLandMark::OnNMDblclkList(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L214) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L214) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L216) **assignment_expression** `*pResult = 0`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L218) **if_statement** `if ( !m_pGLLand )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L218) **return_statement** `return;`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L218) **unary_expression** `!m_pGLLand`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L220) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L220) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L220) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L221) **binary_expression** `nSelect == -1`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L221) **if_statement** `if( nSelect == -1 )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L221) **return_statement** `return;`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L223) **call_expression** `m_List.GetItemData( nSelect )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L223) **cast_expression** `(PLANDMARK)m_List.GetItemData( nSelect )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L223) **init_declarator** `pLandMark = (PLANDMARK)m_List.GetItemData( nSelect )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L224) **if_statement** `if ( pLandMark )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L226) **init_declarator** `vPOS = pLandMark->m_pAffineParts->vTrans`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L227) **call_expression** `JumpTo( vPOS )`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageLandMark, CPropertyPage)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L37) **call_expression** `BEGIN_MESSAGE_MAP(CPageLandMark, CPropertyPage)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L38) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NEW, OnBnClickedButtonNew)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EDIT, OnBnClickedButtonEdit)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_DELETE, OnBnClickedButtonDelete)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REBUILDNAME, OnBnClickedButtonRebuildname)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L43) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST, OnNMDblclkList)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L44) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L37)
- [`BuildLandMarkTree`](../../symbols/ca.md#sym-caf8d86d59e54b90a174f68bf3ab2902db98ee71): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L170)
- [`CameraJump`](../../symbols/f8.md#sym-f803d67a3cb302d5cf306c5c305ba14eb7d44e4c): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L130)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L51)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L22)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L33)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L82), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L182), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L203)
- [`DelLandMark`](../../symbols/82.md#sym-82c83796b85fb43336f4f180db252465d717c38f): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L169)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L93)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L32)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L44)
- [`EnsureVisible`](../../symbols/94.md#sym-949588cf2052fe7ad510b7ed0051e3a2e6970527): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L122)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L195)
- [`GetCheck`](../../symbols/75.md#sym-757158b114efe6c4045d9301989f063f1153579e): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L163)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L59)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L130)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L117), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L161)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L148), [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L166), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L223)
- [`GetLandMarkList`](../../symbols/7b.md#sym-7b47f4b7d6109ba9bd4aafc38bfd4bd50ef2f104): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L102), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L191)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L92), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L145), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L220)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L179)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L196)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L13)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L73)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L105)
- [`JumpTo`](../../symbols/ae.md#sym-ae413c35bdc59364054438a6912ee5b79ef7aee6): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L227)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L179)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L42)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L43)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L50)
- [`PageActive`](../../symbols/c0.md#sym-c03bfe9147b42d1c5795c46a46399aea70c30bcb): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L209)
- [`PageEditLandMark`](../../symbols/4c.md#sym-4c439a2acaaea10746d53054b2cc9028e4d92e09): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L138), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L152)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L27)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L58)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L109)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L123)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L108)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L100), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L115)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L108)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L214)
- [`sprintf`](../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L106)

## Lexical fallback (review macro or parser coverage)
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L30) `void CPageLandMark::DoDataExchange(CDataExchange* pDX)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L79) `void CPageLandMark::DataSet( GLLandMan* pLand )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageLandMark.cpp#L212) `void CPageLandMark::OnNMDblclkList(NMHDR *pNMHDR, LRESULT *pResult)`
