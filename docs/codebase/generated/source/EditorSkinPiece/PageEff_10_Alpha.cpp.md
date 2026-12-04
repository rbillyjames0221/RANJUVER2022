# RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp

Source: [RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp)

- Encoding: `utf-8-sig`; lines: 144
- Parsed function definitions: 11; syntax errors: 0
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L5) `EditorSkinPiece.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L6) `EditorSkinPieceView.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPieceView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L7) `PageEff_10_Alpha.h` — relative-exact: [RanSource/EditorSkinPiece/PageEff_10_Alpha.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinPiece/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L15-L25) `CPageEff_10_Alpha::CPageEff_10_Alpha(LOGFONT logfont) : CPropertyPage(CPageEff_10_Alpha::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )` → [`CPageEff_10_Alpha`](../../symbols/5f.md#sym-5f4ea6106cc5690a3ddc163660ae684d3f12b0d2)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L27-L30) `CPageEff_10_Alpha::~CPageEff_10_Alpha()` → [`~CPageEff_10_Alpha`](../../symbols/35.md#sym-356d27374e11350f80aba096b428bb4d29b9b013)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L32-L35) `void CPageEff_10_Alpha::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L46-L55) `BOOL CPageEff_10_Alpha::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L57-L65) `void CPageEff_10_Alpha::DataSet( DxSkinPiece* pPiece, DxEffCharAlpha* pEff, BOOL bADD )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L67–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L67-L73) `void CPageEff_10_Alpha::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L75–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L75-L85) `void CPageEff_10_Alpha::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L87–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L87-L113) `BOOL CPageEff_10_Alpha::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L115-L118) `void CPageEff_10_Alpha::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)
- [L120–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L120-L130) `void CPageEff_10_Alpha::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L132–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L132-L144) `void CPageEff_10_Alpha::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)

### CPageEff_10_Alpha::CPageEff_10_Alpha — [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L15-L25)

`CPageEff_10_Alpha::CPageEff_10_Alpha(LOGFONT logfont) : CPropertyPage(CPageEff_10_Alpha::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L22) **assignment_expression** `m_bDlgInit = FALSE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L23) **assignment_expression** `m_pFont = new CFont()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L23) **new_expression** `new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L24) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEff_10_Alpha::~CPageEff_10_Alpha — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L27-L30)

`CPageEff_10_Alpha::~CPageEff_10_Alpha()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L29) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEff_10_Alpha::DoDataExchange — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L32-L35)

`void CPageEff_10_Alpha::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L34) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEff_10_Alpha::OnInitDialog — [L46–55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L46-L55)

`BOOL CPageEff_10_Alpha::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L48) **call_expression** `CPropertyPage::OnInitDialog()`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L49) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L50) **assignment_expression** `m_bDlgInit = TRUE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L52) **call_expression** `ResetTool()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L54) **return_statement** `return TRUE;`

### CPageEff_10_Alpha::DataSet — [L57–65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L57-L65)

`void CPageEff_10_Alpha::DataSet( DxSkinPiece* pPiece, DxEffCharAlpha* pEff, BOOL bADD )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L59) **assignment_expression** `m_pPiece = pPiece`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L60) **assignment_expression** `m_pEff = pEff`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L61) **assignment_expression** `m_bADD = bADD`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L63) **call_expression** `ResetTool()`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L64) **call_expression** `DataShow()`

### CPageEff_10_Alpha::ResetTool — [L67–73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L67-L73)

`void CPageEff_10_Alpha::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L69) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_TRANSLUCENT, FALSE )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L70) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_ALPHA, 1.0f )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L71) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_PLAYTIME, 1.0f )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L72) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_WAITTIME, 1.0f )`

### CPageEff_10_Alpha::DataShow — [L75–85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L75-L85)

`void CPageEff_10_Alpha::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L77) **if_statement** `if ( !m_pPiece )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L77) **return_statement** `return;`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L77) **unary_expression** `!m_pPiece`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L78) **if_statement** `if ( !m_pEff )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L78) **return_statement** `return;`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L78) **unary_expression** `!m_pEff`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L80) **call_expression** `m_pEff->GetProperty()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L80) **cast_expression** `(EFFCHAR_PROPERTY_ALPHA*)m_pEff->GetProperty()`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L80) **init_declarator** `* pProp = (EFFCHAR_PROPERTY_ALPHA*)m_pEff->GetProperty()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L81) **binary_expression** `pProp->m_dwFlags&USETRANSLUCENT`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L81) **call_expression** `SetWin_Check( this, IDC_CHECK_CA_USE_TRANSLUCENT, pProp->m_dwFlags&USETRANSLUCENT )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L82) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_ALPHA, pProp->m_fAlpha )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L83) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_PLAYTIME, pProp->m_fPlayTime )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L84) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CA_WAITTIME, pProp->m_fWaitTime )`

### CPageEff_10_Alpha::DataSave — [L87–113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L87-L113)

`BOOL CPageEff_10_Alpha::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L89) **if_statement** `if ( !m_pPiece )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L89) **return_statement** `return FALSE;`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L89) **unary_expression** `!m_pPiece`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L90) **if_statement** `if ( !m_pEff )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L90) **return_statement** `return FALSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L90) **unary_expression** `!m_pEff`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L93) **call_expression** `GetWin_Check ( this, IDC_CHECK_CA_USE_TRANSLUCENT )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L93) **call_expression** `SetCheck_Flags ( GetWin_Check ( this, IDC_CHECK_CA_USE_TRANSLUCENT ), sProperty.m_dwFlags, USETRANSLUCENT )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L94) **assignment_expression** `sProperty.m_fAlpha = GetWin_Num_float( this, IDC_EDIT_CA_ALPHA )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L94) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_ALPHA )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L95) **assignment_expression** `sProperty.m_fPlayTime = GetWin_Num_float( this, IDC_EDIT_CA_PLAYTIME )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L95) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_PLAYTIME )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L96) **assignment_expression** `sProperty.m_fWaitTime = GetWin_Num_float( this, IDC_EDIT_CA_WAITTIME )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L96) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CA_WAITTIME )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L98) **call_expression** `m_pEff->SetProperty( &sProperty )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99) **call_expression** `CEditorSkinPieceView::GetView()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99) **call_expression** `CEditorSkinPieceView::GetView()->Get3DDevice()`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99) **call_expression** `m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99) **init_declarator** `hr = m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L100) **call_expression** `FAILED(hr)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L100) **if_statement** `if ( FAILED(hr) )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L102) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L102) **call_expression** `GetSafeHwnd()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L103) **return_statement** `return FALSE;`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L106) **if_statement** `if ( m_bADD )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L108) **call_expression** `m_pPiece->AddEffList( m_pEff )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L109) **assignment_expression** `m_bADD = FALSE`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L112) **return_statement** `return TRUE;`

### CPageEff_10_Alpha::OnBnClickedButtonApply — [L115–118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L115-L118)

`void CPageEff_10_Alpha::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L117) **call_expression** `DataSave()`

### CPageEff_10_Alpha::OnBnClickedButtonSave — [L120–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L120-L130)

`void CPageEff_10_Alpha::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L122) **call_expression** `DataSave()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L122) **if_statement** `if ( DataSave() )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L124) **assignment_expression** `m_pPiece = NULL`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L125) **assignment_expression** `m_pEff = NULL`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L127) **if_statement** `if ( m_pSheetTab )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L128) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_10_Alpha::OnBnClickedButtonClose — [L132–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L132-L144)

`void CPageEff_10_Alpha::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L134) **if_statement** `if ( m_pSheetTab )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L136) **assignment_expression** `m_pPiece = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L137) **assignment_expression** `m_pEff = NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L139) **if_statement** `if ( m_bADD )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L140) **call_expression** `SAFE_DELETE( m_pEff )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L142) **call_expression** `m_pSheetTab->ShowMain()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageEff_10_Alpha, CPropertyPage)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CPageEff_10_Alpha, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddEffList`](../../symbols/b3.md#sym-b3d21499b4bded45df4f19a6342fbde05204b921): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L108)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L38)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L49)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L24)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L117), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L122)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L64)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L34)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L42)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L100)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99)
- [`GetProperty`](../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86): [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L80)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L102)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L99)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L93)
- [`GetWin_Num_float`](../../symbols/cc.md#sym-cc4e7b4f9937d96f0159c294ffe0374c707b0d81): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L94), [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L95), [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L96)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L13)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L102)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L41)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L48)
- [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L52), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L63)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L29), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L140)
- [`SetCheck_Flags`](../../symbols/c5.md#sym-c5c76689b076f47598e2384e59cd94f53cb2d85e): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L93)
- [`SetProperty`](../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L98)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L69), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L81)
- [`SetWin_Num_float`](../../symbols/ad.md#sym-adf78649ed0c37645f3ca41170af0d08de712470): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L72), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L82), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L83), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L84)
- [`ShowMain`](../../symbols/7d.md#sym-7d9102d50fe4557a52a166f9869a7fee56844cc1): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L128), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L142)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L32) `void CPageEff_10_Alpha::DoDataExchange(CDataExchange* pDX)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_10_Alpha.cpp#L57) `void CPageEff_10_Alpha::DataSet( DxSkinPiece* pPiece, DxEffCharAlpha* pEff, BOOL bADD )`
