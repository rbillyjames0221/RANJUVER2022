# RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp

Source: [RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp)

- Encoding: `utf-8-sig`; lines: 133
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L5) `EditorSkinPiece.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L6) `EditorSkinPieceView.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPieceView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L7) `PageEff_13_NoAlpha.h` — relative-exact: [RanSource/EditorSkinPiece/PageEff_13_NoAlpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinPiece/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L15-L25) `CPageEff_13_NoAlpha::CPageEff_13_NoAlpha(LOGFONT logfont) : CPropertyPage(CPageEff_13_NoAlpha::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )` → [`CPageEff_13_NoAlpha`](../../symbols/63.md#sym-63d359176337fd9d901b7baa831229e98fe50e15)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L27-L30) `CPageEff_13_NoAlpha::~CPageEff_13_NoAlpha()` → [`~CPageEff_13_NoAlpha`](../../symbols/11.md#sym-11d49b962605e7061d4e90d85bf394478a7db852)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L32-L35) `void CPageEff_13_NoAlpha::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L46-L55) `BOOL CPageEff_13_NoAlpha::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L57-L65) `void CPageEff_13_NoAlpha::DataSet( DxSkinPiece* pPiece, DxEffCharNoAlpha* pEff, BOOL bADD )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L67-L69) `void CPageEff_13_NoAlpha::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L71–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L71-L78) `void CPageEff_13_NoAlpha::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L80–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L80-L102) `BOOL CPageEff_13_NoAlpha::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L104–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L104-L107) `void CPageEff_13_NoAlpha::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)
- [L109–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L109-L119) `void CPageEff_13_NoAlpha::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L121–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L121-L133) `void CPageEff_13_NoAlpha::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)

### CPageEff_13_NoAlpha::CPageEff_13_NoAlpha — [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L15-L25)

`CPageEff_13_NoAlpha::CPageEff_13_NoAlpha(LOGFONT logfont) : CPropertyPage(CPageEff_13_NoAlpha::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L22) **assignment_expression** `m_bDlgInit = FALSE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L23) **assignment_expression** `m_pFont = new CFont()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L23) **new_expression** `new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L24) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEff_13_NoAlpha::~CPageEff_13_NoAlpha — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L27-L30)

`CPageEff_13_NoAlpha::~CPageEff_13_NoAlpha()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L29) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEff_13_NoAlpha::DoDataExchange — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L32-L35)

`void CPageEff_13_NoAlpha::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L34) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEff_13_NoAlpha::OnInitDialog — [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L46-L55)

`BOOL CPageEff_13_NoAlpha::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L48) **call_expression** `CPropertyPage::OnInitDialog()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L49) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L50) **assignment_expression** `m_bDlgInit = TRUE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L52) **call_expression** `ResetTool()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L54) **return_statement** `return TRUE;`

### CPageEff_13_NoAlpha::DataSet — [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L57-L65)

`void CPageEff_13_NoAlpha::DataSet( DxSkinPiece* pPiece, DxEffCharNoAlpha* pEff, BOOL bADD )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L59) **assignment_expression** `m_pPiece = pPiece`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L60) **assignment_expression** `m_pEff = pEff`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L61) **assignment_expression** `m_bADD = bADD`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L63) **call_expression** `ResetTool()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L64) **call_expression** `DataShow()`

### CPageEff_13_NoAlpha::ResetTool — [L67–69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L67-L69)

`void CPageEff_13_NoAlpha::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageEff_13_NoAlpha::DataShow — [L71–78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L71-L78)

`void CPageEff_13_NoAlpha::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L73) **if_statement** `if ( !m_pPiece )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L73) **return_statement** `return;`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L73) **unary_expression** `!m_pPiece`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L74) **if_statement** `if ( !m_pEff )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L74) **return_statement** `return;`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L74) **unary_expression** `!m_pEff`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L76) **call_expression** `m_pEff->GetProperty()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L76) **cast_expression** `(EFFCHAR_PROPERTY_NOALPHA*)m_pEff->GetProperty()`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L76) **init_declarator** `* pProp = (EFFCHAR_PROPERTY_NOALPHA*)m_pEff->GetProperty()`

### CPageEff_13_NoAlpha::DataSave — [L80–102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L80-L102)

`BOOL CPageEff_13_NoAlpha::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L82) **if_statement** `if ( !m_pPiece )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L82) **return_statement** `return FALSE;`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L82) **unary_expression** `!m_pPiece`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L83) **if_statement** `if ( !m_pEff )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L83) **return_statement** `return FALSE;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L83) **unary_expression** `!m_pEff`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L87) **call_expression** `m_pEff->SetProperty( &sProperty )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88) **call_expression** `CEditorSkinPieceView::GetView()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88) **call_expression** `CEditorSkinPieceView::GetView()->Get3DDevice()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88) **call_expression** `m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88) **init_declarator** `hr = m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L89) **call_expression** `FAILED(hr)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L89) **if_statement** `if ( FAILED(hr) )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L91) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L91) **call_expression** `GetSafeHwnd()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L92) **return_statement** `return FALSE;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L95) **if_statement** `if ( m_bADD )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L97) **call_expression** `m_pPiece->AddEffList( m_pEff )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L98) **assignment_expression** `m_bADD = FALSE`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L101) **return_statement** `return TRUE;`

### CPageEff_13_NoAlpha::OnBnClickedButtonApply — [L104–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L104-L107)

`void CPageEff_13_NoAlpha::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L106) **call_expression** `DataSave()`

### CPageEff_13_NoAlpha::OnBnClickedButtonSave — [L109–119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L109-L119)

`void CPageEff_13_NoAlpha::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L111) **call_expression** `DataSave()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L111) **if_statement** `if ( DataSave() )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L113) **assignment_expression** `m_pPiece = NULL`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L114) **assignment_expression** `m_pEff = NULL`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L116) **if_statement** `if ( m_pSheetTab )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L117) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_13_NoAlpha::OnBnClickedButtonClose — [L121–133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L121-L133)

`void CPageEff_13_NoAlpha::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L123) **if_statement** `if ( m_pSheetTab )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L125) **assignment_expression** `m_pPiece = NULL`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L126) **assignment_expression** `m_pEff = NULL`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L128) **if_statement** `if ( m_bADD )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L129) **call_expression** `SAFE_DELETE( m_pEff )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L131) **call_expression** `m_pSheetTab->ShowMain()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageEff_13_NoAlpha, CPropertyPage)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CPageEff_13_NoAlpha, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddEffList`](../../symbols/b3.md#sym-b3d21499b4bded45df4f19a6342fbde05204b921): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L97)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L38)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L49)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L24)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L106), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L111)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L64)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L34)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L42)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L89)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88)
- [`GetProperty`](../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L76)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L91)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L88)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L13)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L91)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L41)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L48)
- [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L52), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L63)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L29), [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L129)
- [`SetProperty`](../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L87)
- [`ShowMain`](../../symbols/7d.md#sym-7d9102d50fe4557a52a166f9869a7fee56844cc1): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L117), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L131)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L32) `void CPageEff_13_NoAlpha::DoDataExchange(CDataExchange* pDX)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_13_NoAlpha.cpp#L57) `void CPageEff_13_NoAlpha::DataSet( DxSkinPiece* pPiece, DxEffCharNoAlpha* pEff, BOOL bADD )`
