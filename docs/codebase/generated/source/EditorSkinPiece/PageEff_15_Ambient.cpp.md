# RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp

Source: [RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp)

- Encoding: `utf-8-sig`; lines: 172
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L5) `EditorSkinPiece.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L6) `EditorSkinPieceView.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPieceView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L7) `PageEff_15_Ambient.h` — relative-exact: [RanSource/EditorSkinPiece/PageEff_15_Ambient.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinPiece/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L10) `SelColorDlg.h` — relative-exact: [RanSource/EditorSkinPiece/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SelColorDlg.h)

## Function list
- [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L16-L26) `CPageEff_15_Ambient::CPageEff_15_Ambient(LOGFONT logfont) : CPropertyPage(CPageEff_15_Ambient::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )` → [`CPageEff_15_Ambient`](../../symbols/c6.md#sym-c643fe8ec66f572f879b37e90914aea162735274)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L28-L31) `CPageEff_15_Ambient::~CPageEff_15_Ambient()` → [`~CPageEff_15_Ambient`](../../symbols/bd.md#sym-bd2785ac2a23bafae851eb1857b22d1490993f6a)
- [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L33-L36) `void CPageEff_15_Ambient::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L48–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L48-L57) `BOOL CPageEff_15_Ambient::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L59–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L59-L67) `void CPageEff_15_Ambient::DataSet( DxSkinPiece* pPiece, DxEffCharAmbient* pEff, BOOL bADD )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L69–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L69-L79) `void CPageEff_15_Ambient::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L81–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L81-L94) `void CPageEff_15_Ambient::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L96–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L96-L125) `BOOL CPageEff_15_Ambient::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L127-L130) `void CPageEff_15_Ambient::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)
- [L132–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L132-L142) `void CPageEff_15_Ambient::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L144–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L144-L156) `void CPageEff_15_Ambient::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)
- [L158–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L158-L172) `void CPageEff_15_Ambient::OnBnClickedButtonCaColor()` → [`OnBnClickedButtonCaColor`](../../symbols/f8.md#sym-f811ce187e4a907828e21bde01a253ecf18b15df)

### CPageEff_15_Ambient::CPageEff_15_Ambient — [L16–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L16-L26)

`CPageEff_15_Ambient::CPageEff_15_Ambient(LOGFONT logfont) : CPropertyPage(CPageEff_15_Ambient::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L23) **assignment_expression** `m_bDlgInit = FALSE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L24) **assignment_expression** `m_pFont = new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L24) **new_expression** `new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L25) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEff_15_Ambient::~CPageEff_15_Ambient — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L28-L31)

`CPageEff_15_Ambient::~CPageEff_15_Ambient()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEff_15_Ambient::DoDataExchange — [L33–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L33-L36)

`void CPageEff_15_Ambient::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEff_15_Ambient::OnInitDialog — [L48–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L48-L57)

`BOOL CPageEff_15_Ambient::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L50) **call_expression** `CPropertyPage::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L51) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L52) **assignment_expression** `m_bDlgInit = TRUE`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L54) **call_expression** `ResetTool()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L56) **return_statement** `return TRUE;`

### CPageEff_15_Ambient::DataSet — [L59–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L59-L67)

`void CPageEff_15_Ambient::DataSet( DxSkinPiece* pPiece, DxEffCharAmbient* pEff, BOOL bADD )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L61) **assignment_expression** `m_pPiece = pPiece`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L62) **assignment_expression** `m_pEff = pEff`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L63) **assignment_expression** `m_bADD = bADD`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L65) **call_expression** `ResetTool()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L66) **call_expression** `DataShow()`

### CPageEff_15_Ambient::ResetTool — [L69–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L69-L79)

`void CPageEff_15_Ambient::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L71) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_ALLTIME, FALSE )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L72) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_TEXCOLOR, FALSE )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L74) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_FULLTIME, 1.0f )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L75) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_A, 1.0f )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L76) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_R, 1.0f )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L77) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_G, 1.0f )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L78) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_B, 1.0f )`

### CPageEff_15_Ambient::DataShow — [L81–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L81-L94)

`void CPageEff_15_Ambient::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L83) **if_statement** `if ( !m_pPiece )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L83) **return_statement** `return;`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L83) **unary_expression** `!m_pPiece`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L84) **if_statement** `if ( !m_pEff )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L84) **return_statement** `return;`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L84) **unary_expression** `!m_pEff`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L86) **call_expression** `m_pEff->GetProperty()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L86) **cast_expression** `(EFFCHAR_PROPERTY_AMBIENT*)m_pEff->GetProperty()`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L86) **init_declarator** `* pProp = (EFFCHAR_PROPERTY_AMBIENT*)m_pEff->GetProperty()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L87) **binary_expression** `pProp->m_dwFlage&USEALL`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L87) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_ALLTIME, pProp->m_dwFlage&USEALL )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L88) **binary_expression** `pProp->m_dwFlage&USETEXCOLOR`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L88) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_TEXCOLOR, pProp->m_dwFlage&USETEXCOLOR )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L89) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_FULLTIME, pProp->m_fFullTime )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L90) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_A, pProp->m_cColor.a )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L91) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_R, pProp->m_cColor.r )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L92) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_G, pProp->m_cColor.g )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L93) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_B, pProp->m_cColor.b )`

### CPageEff_15_Ambient::DataSave — [L96–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L96-L125)

`BOOL CPageEff_15_Ambient::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L98) **if_statement** `if ( !m_pPiece )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L98) **return_statement** `return FALSE;`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L98) **unary_expression** `!m_pPiece`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L99) **if_statement** `if ( !m_pEff )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L99) **return_statement** `return FALSE;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L99) **unary_expression** `!m_pEff`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L102) **call_expression** `GetWin_Check ( this, IDC_CHECK_CA_USE_ALLTIME )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L102) **call_expression** `SetCheck_Flags ( GetWin_Check ( this, IDC_CHECK_CA_USE_ALLTIME ), sProperty.m_dwFlage, USEALL )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L103) **call_expression** `GetWin_Check ( this, IDC_CHECK_CA_USE_TEXCOLOR )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L103) **call_expression** `SetCheck_Flags ( GetWin_Check ( this, IDC_CHECK_CA_USE_TEXCOLOR ), sProperty.m_dwFlage, USETEXCOLOR )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L104) **assignment_expression** `sProperty.m_fFullTime = GetWin_Num_float( this, IDC_EDIT_CA_FULLTIME )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L104) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_FULLTIME )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L105) **assignment_expression** `sProperty.m_cColor.a = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_A )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L105) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_A )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L106) **assignment_expression** `sProperty.m_cColor.r = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_R )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L106) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_R )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L107) **assignment_expression** `sProperty.m_cColor.g = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_G )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L107) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_G )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L108) **assignment_expression** `sProperty.m_cColor.b = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_B )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L108) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_B )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L110) **call_expression** `m_pEff->SetProperty( &sProperty )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111) **call_expression** `CEditorSkinPieceView::GetView()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111) **call_expression** `CEditorSkinPieceView::GetView()->Get3DDevice()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111) **call_expression** `m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111) **init_declarator** `hr = m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L112) **call_expression** `FAILED(hr)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L112) **if_statement** `if ( FAILED(hr) )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L114) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L114) **call_expression** `GetSafeHwnd()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L115) **return_statement** `return FALSE;`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L118) **if_statement** `if ( m_bADD )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L120) **call_expression** `m_pPiece->AddEffList( m_pEff )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L121) **assignment_expression** `m_bADD = FALSE`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L124) **return_statement** `return TRUE;`

### CPageEff_15_Ambient::OnBnClickedButtonApply — [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L127-L130)

`void CPageEff_15_Ambient::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L129) **call_expression** `DataSave()`

### CPageEff_15_Ambient::OnBnClickedButtonSave — [L132–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L132-L142)

`void CPageEff_15_Ambient::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L134) **call_expression** `DataSave()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L134) **if_statement** `if ( DataSave() )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L136) **assignment_expression** `m_pPiece = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L137) **assignment_expression** `m_pEff = NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L139) **if_statement** `if ( m_pSheetTab )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L140) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_15_Ambient::OnBnClickedButtonClose — [L144–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L144-L156)

`void CPageEff_15_Ambient::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L146) **if_statement** `if ( m_pSheetTab )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L148) **assignment_expression** `m_pPiece = NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L149) **assignment_expression** `m_pEff = NULL`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L151) **if_statement** `if ( m_bADD )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L152) **call_expression** `SAFE_DELETE( m_pEff )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L154) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_15_Ambient::OnBnClickedButtonCaColor — [L158–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L158-L172)

`void CPageEff_15_Ambient::OnBnClickedButtonCaColor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L160) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_R )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L160) **init_declarator** `fColor_r = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_R )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L161) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_G )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L161) **init_declarator** `fColor_g = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_G )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L162) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_COLOR_B )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L162) **init_declarator** `fColor_b = GetWin_Num_float( this, IDC_EDIT_CA_COLOR_B )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **binary_expression** `fColor_b * 255.0f`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **binary_expression** `fColor_g * 255.0f`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **binary_expression** `fColor_r * 255.0f`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **call_expression** `BYTE( fColor_b * 255.0f )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **call_expression** `BYTE( fColor_g * 255.0f )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **call_expression** `BYTE( fColor_r * 255.0f )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164) **init_declarator** `dlg( BYTE( fColor_r * 255.0f ), BYTE( fColor_g * 255.0f ), BYTE( fColor_b * 255.0f ) )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L165) **binary_expression** `dlg.DoModal () == IDOK`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L165) **call_expression** `dlg.DoModal ()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L165) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L167) **call_expression** `dlg.GetColor()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L167) **init_declarator** `crNewColor = dlg.GetColor()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168) **binary_expression** `GetRValue( crNewColor ) / 255.0f`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168) **call_expression** `GetRValue( crNewColor )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_R, float( GetRValue( crNewColor ) / 255.0f ) )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168) **call_expression** `float( GetRValue( crNewColor ) / 255.0f )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169) **binary_expression** `GetGValue( crNewColor ) / 255.0f`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169) **call_expression** `GetGValue( crNewColor )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_G, float( GetGValue( crNewColor ) / 255.0f ) )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169) **call_expression** `float( GetGValue( crNewColor ) / 255.0f )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170) **binary_expression** `GetBValue( crNewColor ) / 255.0f`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170) **call_expression** `GetBValue( crNewColor )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_COLOR_B, float( GetBValue( crNewColor ) / 255.0f ) )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170) **call_expression** `float( GetBValue( crNewColor ) / 255.0f )`

## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L14) **call_expression** `IMPLEMENT_DYNAMIC(CPageEff_15_Ambient, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L39) **call_expression** `BEGIN_MESSAGE_MAP(CPageEff_15_Ambient, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CA_COLOR, OnBnClickedButtonCaColor)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L44) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddEffList`](../../symbols/b3.md#sym-b3d21499b4bded45df4f19a6342fbde05204b921): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L120)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L39)
- [`BYTE`](../../symbols/1d.md#sym-1d7caa593761d5e9b3a933c7c28bf276e5fe0725): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L164)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L51)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L25)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L129), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L134)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L66)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L35)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L165)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L44)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L112)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111)
- [`GetBValue`](../../symbols/c8.md#sym-c8e478c47f50c6f2edd200531d6a7ad9e5299b68): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170)
- [`GetColor`](../../symbols/3e.md#sym-3e022faf1c7aeb9464839c68e983c7aa24318558): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L167)
- [`GetGValue`](../../symbols/56.md#sym-56244c902b933fb7df1a028077b7d5ed956b74e4): [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169)
- [`GetProperty`](../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L86)
- [`GetRValue`](../../symbols/3c.md#sym-3c87e04314c458251011b83faf4688ec0166b1b0): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L114)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L111)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L103)
- [`GetWin_Num_float`](../../symbols/cc.md#sym-cc4e7b4f9937d96f0159c294ffe0374c707b0d81): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L104), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L105), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L106), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L108), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L160), [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L161), [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L162)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L14)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L114)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L43)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L50)
- [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L54), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L65)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L30), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L152)
- [`SetCheck_Flags`](../../symbols/c5.md#sym-c5c76689b076f47598e2384e59cd94f53cb2d85e): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L103)
- [`SetProperty`](../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L110)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L72), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L88)
- [`SetWin_Num_float`](../../symbols/ad.md#sym-adf78649ed0c37645f3ca41170af0d08de712470): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L78), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L93), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170)
- [`ShowMain`](../../symbols/7d.md#sym-7d9102d50fe4557a52a166f9869a7fee56844cc1): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L140), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L154)
- [`float`](../../symbols/68.md#sym-685e80366130387cb75c055248326976d16fdf8d): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L168), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L169), [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L170)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L33) `void CPageEff_15_Ambient::DoDataExchange(CDataExchange* pDX)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_15_Ambient.cpp#L59) `void CPageEff_15_Ambient::DataSet( DxSkinPiece* pPiece, DxEffCharAmbient* pEff, BOOL bADD )`
