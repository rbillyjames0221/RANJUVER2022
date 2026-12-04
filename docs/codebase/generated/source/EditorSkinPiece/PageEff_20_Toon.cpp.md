# RanSource/EditorSkinPiece/PageEff_20_Toon.cpp

Source: [RanSource/EditorSkinPiece/PageEff_20_Toon.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp)

- Encoding: `utf-8-sig`; lines: 174
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinPiece/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L5) `EditorSkinPiece.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPiece.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPiece.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L6) `EditorSkinPieceView.h` — relative-exact: [RanSource/EditorSkinPiece/EditorSkinPieceView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/EditorSkinPieceView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L7) `PageEff_20_Toon.h` — relative-exact: [RanSource/EditorSkinPiece/PageEff_20_Toon.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinPiece/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)

## Function list
- [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L15-L25) `CPageEff_20_Toon::CPageEff_20_Toon(LOGFONT logfont) : CPropertyPage(CPageEff_20_Toon::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )` → [`CPageEff_20_Toon`](../../symbols/c1.md#sym-c10dd86bc31cbfa8cae517957a898d3740836dcf)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L27-L30) `CPageEff_20_Toon::~CPageEff_20_Toon()` → [`~CPageEff_20_Toon`](../../symbols/78.md#sym-78d775c33f55ed910a0b3ca9e7ad8b1b59095fff)
- [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L32-L35) `void CPageEff_20_Toon::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L48–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L48-L57) `BOOL CPageEff_20_Toon::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L59–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L59-L67) `void CPageEff_20_Toon::DataSet( DxSkinPiece* pPiece, DxEffCharToon* pEff, BOOL bADD )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L69–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L69-L76) `void CPageEff_20_Toon::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L78–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L78-L90) `void CPageEff_20_Toon::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L92–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L92-L125) `BOOL CPageEff_20_Toon::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L127-L130) `void CPageEff_20_Toon::OnBnClickedButtonApply()` → [`OnBnClickedButtonApply`](../../symbols/3f.md#sym-3f0412b63937f4d6db536f5a5c9b45b64d9571ed)
- [L132–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L132-L142) `void CPageEff_20_Toon::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L144–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L144-L156) `void CPageEff_20_Toon::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)
- [L158–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L158-L165) `void CPageEff_20_Toon::OnBnClickedButtonCtnTex()` → [`OnBnClickedButtonCtnTex`](../../symbols/45.md#sym-4570eaadfe8864f749d4cfdc10c78135553d3d64)
- [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L167-L174) `void CPageEff_20_Toon::OnBnClickedButtonCtnOblique()` → [`OnBnClickedButtonCtnOblique`](../../symbols/7e.md#sym-7e0fdcd619876f2bbe9ed3e475ec41d42c5413a2)

### CPageEff_20_Toon::CPageEff_20_Toon — [L15–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L15-L25)

`CPageEff_20_Toon::CPageEff_20_Toon(LOGFONT logfont) : CPropertyPage(CPageEff_20_Toon::IDD) , m_pFont ( NULL ) , m_pPiece( NULL ) , m_pEff( NULL ) , m_bADD( FALSE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L22) **assignment_expression** `m_bDlgInit = FALSE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L23) **assignment_expression** `m_pFont = new CFont()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L23) **new_expression** `new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L24) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEff_20_Toon::~CPageEff_20_Toon — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L27-L30)

`CPageEff_20_Toon::~CPageEff_20_Toon()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L29) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEff_20_Toon::DoDataExchange — [L32–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L32-L35)

`void CPageEff_20_Toon::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L34) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageEff_20_Toon::OnInitDialog — [L48–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L48-L57)

`BOOL CPageEff_20_Toon::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L50) **call_expression** `CPropertyPage::OnInitDialog()`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L51) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L52) **assignment_expression** `m_bDlgInit = TRUE`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L54) **call_expression** `ResetTool()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L56) **return_statement** `return TRUE;`

### CPageEff_20_Toon::DataSet — [L59–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L59-L67)

`void CPageEff_20_Toon::DataSet( DxSkinPiece* pPiece, DxEffCharToon* pEff, BOOL bADD )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L61) **assignment_expression** `m_pPiece = pPiece`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L62) **assignment_expression** `m_pEff = pEff`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L63) **assignment_expression** `m_bADD = bADD`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L65) **call_expression** `ResetTool()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L66) **call_expression** `DataShow()`

### CPageEff_20_Toon::ResetTool — [L69–76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L69-L76)

`void CPageEff_20_Toon::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L71) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CTN_SIZE, 1.0f )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L72) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CTN_ADDSIZE, 1.0f )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L73) **call_expression** `SetWin_Text( this, IDC_EDIT_CTN_TEX, "<string>" )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L74) **call_expression** `SetWin_Check( this, IDC_CHECK_CTN_USE_OBLIQUE, FALSE )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L75) **call_expression** `SetWin_Text( this, IDC_EDIT_CTN_OBLIQUE, "<string>" )`

### CPageEff_20_Toon::DataShow — [L78–90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L78-L90)

`void CPageEff_20_Toon::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L80) **if_statement** `if ( !m_pPiece )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L80) **return_statement** `return;`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L80) **unary_expression** `!m_pPiece`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L81) **if_statement** `if ( !m_pEff )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L81) **return_statement** `return;`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L81) **unary_expression** `!m_pEff`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L83) **call_expression** `m_pEff->GetProperty()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L83) **cast_expression** `(EFFCHAR_PROPERTY_TOON*)m_pEff->GetProperty()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L83) **init_declarator** `* pProp = (EFFCHAR_PROPERTY_TOON*)m_pEff->GetProperty()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L84) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CTN_SIZE, pProp->m_fSize )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L85) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CTN_ADDSIZE, pProp->m_fSizeADD )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L86) **call_expression** `SetWin_Text( this, IDC_EDIT_CTN_TEX, pProp->m_szToonTex )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L88) **binary_expression** `pProp->m_dwFlag&USE_OBLIQUE`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L88) **call_expression** `SetWin_Check( this, IDC_CHECK_CTN_USE_OBLIQUE, pProp->m_dwFlag&USE_OBLIQUE)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L89) **call_expression** `SetWin_Text( this, IDC_EDIT_CTN_OBLIQUE, pProp->m_szObliqueTex )`

### CPageEff_20_Toon::DataSave — [L92–125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L92-L125)

`BOOL CPageEff_20_Toon::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L94) **if_statement** `if ( !m_pPiece )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L94) **return_statement** `return FALSE;`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L94) **unary_expression** `!m_pPiece`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L95) **if_statement** `if ( !m_pEff )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L95) **return_statement** `return FALSE;`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L95) **unary_expression** `!m_pEff`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L97) **call_expression** `GetWin_Text( this, IDC_EDIT_CTN_TEX )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L97) **init_declarator** `strTex = GetWin_Text( this, IDC_EDIT_CTN_TEX )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L98) **call_expression** `GetWin_Text( this, IDC_EDIT_CTN_OBLIQUE )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L98) **init_declarator** `strObli = GetWin_Text( this, IDC_EDIT_CTN_OBLIQUE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L101) **assignment_expression** `sProperty.m_fSize = GetWin_Num_float( this, IDC_EDIT_CTN_SIZE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L101) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CTN_SIZE )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L102) **assignment_expression** `sProperty.m_fSizeADD = GetWin_Num_float( this, IDC_EDIT_CTN_ADDSIZE )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L102) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CTN_ADDSIZE )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L103) **call_expression** `StringCchCopy( sProperty.m_szToonTex, 32, strTex.c_str() )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L103) **call_expression** `strTex.c_str()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L104) **call_expression** `StringCchCopy( sProperty.m_szObliqueTex, 32, strObli.c_str() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L104) **call_expression** `strObli.c_str()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L105) **call_expression** `GetWin_Check ( this, IDC_CHECK_CTN_USE_OBLIQUE )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L105) **call_expression** `SetCheck_Flags ( GetWin_Check ( this, IDC_CHECK_CTN_USE_OBLIQUE ), sProperty.m_dwFlag, USE_OBLIQUE )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L107) **call_expression** `m_pEff->SetProperty( &sProperty )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108) **call_expression** `CEditorSkinPieceView::GetView()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108) **call_expression** `CEditorSkinPieceView::GetView()->Get3DDevice()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108) **call_expression** `m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108) **init_declarator** `hr = m_pEff->Create( CEditorSkinPieceView::GetView()->Get3DDevice() )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L109) **call_expression** `FAILED(hr)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L109) **if_statement** `if ( FAILED(hr) )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L111) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L111) **call_expression** `GetSafeHwnd()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L112) **return_statement** `return FALSE;`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L115) **if_statement** `if ( m_bADD )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L117) **call_expression** `m_pPiece->AddEffList( m_pEff )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L118) **assignment_expression** `m_bADD = FALSE`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121) **call_expression** `CEditorSkinPieceView::GetView()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121) **call_expression** `CEditorSkinPieceView::GetView()->Get3DDevice()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121) **call_expression** `m_pPiece->CreateCartoonMesh( CEditorSkinPieceView::GetView()->Get3DDevice(), sProperty.m_fSize, sProperty.m_fSizeADD )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L124) **return_statement** `return TRUE;`

### CPageEff_20_Toon::OnBnClickedButtonApply — [L127–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L127-L130)

`void CPageEff_20_Toon::OnBnClickedButtonApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L129) **call_expression** `DataSave()`

### CPageEff_20_Toon::OnBnClickedButtonSave — [L132–142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L132-L142)

`void CPageEff_20_Toon::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L134) **call_expression** `DataSave()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L134) **if_statement** `if ( DataSave() )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L136) **assignment_expression** `m_pPiece = NULL`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L137) **assignment_expression** `m_pEff = NULL`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L139) **if_statement** `if ( m_pSheetTab )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L140) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_20_Toon::OnBnClickedButtonClose — [L144–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L144-L156)

`void CPageEff_20_Toon::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L146) **if_statement** `if ( m_pSheetTab )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L148) **assignment_expression** `m_pPiece = NULL`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L149) **assignment_expression** `m_pEff = NULL`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L151) **if_statement** `if ( m_bADD )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L152) **call_expression** `SAFE_DELETE( m_pEff )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L154) **call_expression** `m_pSheetTab->ShowMain()`

### CPageEff_20_Toon::OnBnClickedButtonCtnTex — [L158–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L158-L165)

`void CPageEff_20_Toon::OnBnClickedButtonCtnTex()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L160) **init_declarator** `szFilter = "<string>"`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L161) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L161) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L162) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = TextureManager::GetTexturePath()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L162) **call_expression** `TextureManager::GetTexturePath()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L163) **binary_expression** `dlg.DoModal() == IDOK`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L163) **call_expression** `dlg.DoModal()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L163) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164) **call_expression** `SetWin_Text ( this, IDC_EDIT_CTN_TEX, dlg.GetFileName().GetString() )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164) **call_expression** `dlg.GetFileName()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164) **call_expression** `dlg.GetFileName().GetString()`

### CPageEff_20_Toon::OnBnClickedButtonCtnOblique — [L167–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L167-L174)

`void CPageEff_20_Toon::OnBnClickedButtonCtnOblique()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L169) **init_declarator** `szFilter = "<string>"`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L170) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L170) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L171) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = TextureManager::GetTexturePath()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L171) **call_expression** `TextureManager::GetTexturePath()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L172) **binary_expression** `dlg.DoModal() == IDOK`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L172) **call_expression** `dlg.DoModal()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L172) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173) **call_expression** `SetWin_Text ( this, IDC_EDIT_CTN_OBLIQUE, dlg.GetFileName().GetString() )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173) **call_expression** `dlg.GetFileName()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173) **call_expression** `dlg.GetFileName().GetString()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageEff_20_Toon, CPropertyPage)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L38) **call_expression** `BEGIN_MESSAGE_MAP(CPageEff_20_Toon, CPropertyPage)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY, OnBnClickedButtonApply)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CTN_TEX, OnBnClickedButtonCtnTex)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CTN_OBLIQUE, OnBnClickedButtonCtnOblique)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L44) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`AddEffList`](../../symbols/b3.md#sym-b3d21499b4bded45df4f19a6342fbde05204b921): [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L117)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L38)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L51)
- [`Create`](../../symbols/6e.md#sym-6e157c5da4410b7e9de85f5c93026b9176e69064): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108)
- [`CreateCartoonMesh`](../../symbols/fc.md#sym-fcd92b38849941da892f69e0460bb6e34d935c55): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L24)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L129), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L134)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L66)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L34)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L163), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L172)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L44)
- [`FAILED`](../../symbols/8d.md#sym-8d33f3064fd0cf2aaa41f82a9b338d50cbbafde5): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L109)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173)
- [`GetProperty`](../../symbols/14.md#sym-14dd1482b9f8026aa754e24158dafdd7a11c7c86): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L83)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L111)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173)
- [`GetTexturePath`](../../symbols/67.md#sym-679d96187398edb2bcb85f722afaab4bbf862735): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L162), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L171)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L108), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L121)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L105)
- [`GetWin_Num_float`](../../symbols/cc.md#sym-cc4e7b4f9937d96f0159c294ffe0374c707b0d81): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L102)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L97), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L98)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L13)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L111)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L43)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L50)
- [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L54), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L65)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L29), [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L152)
- [`SetCheck_Flags`](../../symbols/c5.md#sym-c5c76689b076f47598e2384e59cd94f53cb2d85e): [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L105)
- [`SetProperty`](../../symbols/15.md#sym-1562b5edf30b192df21434b9764df793e881dfc4): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L107)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L74), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L88)
- [`SetWin_Num_float`](../../symbols/ad.md#sym-adf78649ed0c37645f3ca41170af0d08de712470): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L72), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L84), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L85)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L73), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L75), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L86), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L89), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L164), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L173)
- [`ShowMain`](../../symbols/7d.md#sym-7d9102d50fe4557a52a166f9869a7fee56844cc1): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L140), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L154)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L104)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L104)

## Lexical fallback (review macro or parser coverage)
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L32) `void CPageEff_20_Toon::DoDataExchange(CDataExchange* pDX)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinPiece/PageEff_20_Toon.cpp#L59) `void CPageEff_20_Toon::DataSet( DxSkinPiece* pPiece, DxEffCharToon* pEff, BOOL bADD )`
