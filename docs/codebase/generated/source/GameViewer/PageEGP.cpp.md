# RanSource/GameViewer/PageEGP.cpp

Source: [RanSource/GameViewer/PageEGP.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp)

- Encoding: `utf-8-sig`; lines: 190
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/GameViewer/GameViewer.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L5) `GameViewer.h` — relative-exact: [RanSource/GameViewer/GameViewer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L6) `PageEGP.h` — relative-exact: [RanSource/GameViewer/PageEGP.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/GameViewer/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L9) `GameViewerView.h` — relative-exact: [RanSource/GameViewer/GameViewerView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.h)

## Function list
- [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L15-L22) `CPageEGP::CPageEGP(LOGFONT logfont) : CPropertyPage(CPageEGP::IDD) , m_pFont ( NULL )` → [`CPageEGP`](../../symbols/ff.md#sym-fffc22819ea5f5140d9b96330e28dcb3a58f6f7a)
- [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L24-L27) `CPageEGP::~CPageEGP()` → [`~CPageEGP`](../../symbols/b7.md#sym-b75de38938bab403fb4e1aa8a8ffb9320ac2bd28)
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L29-L33) `void CPageEGP::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L45–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L45-L57) `BOOL CPageEGP::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L59–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L59-L71) `void CPageEGP::LoadFile( std::string strFile )` → [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L73–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L73-L94) `void CPageEGP::DataReset()` → [`DataReset`](../../symbols/8c.md#sym-8c0ca49d4e95b040c93da30a8e53f0234ac517b5)
- [L96–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L96-L129) `void CPageEGP::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L131–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L131-L144) `int CPageEGP::ShowEffSingle( int nIndex, DxEffSingle* pSingle )` → [`ShowEffSingle`](../../symbols/6d.md#sym-6d136fec97ff0b4e1638d01f0f3e4e79667f288b)
- [L146–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L146-L156) `void CPageEGP::OnBnClickedButtonEgpLoad()` → [`OnBnClickedButtonEgpLoad`](../../symbols/86.md#sym-86d5450472510ffb48e7bd5915292a77445824ce)
- [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L158-L164) `void CPageEGP::OnBnClickedButtonEgpReload()` → [`OnBnClickedButtonEgpReload`](../../symbols/e8.md#sym-e8f4d5098d48fa9923fbf07fcf44f7d90918d519)
- [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L166-L172) `void CPageEGP::OnBnClickedButtonEgpPlay()` → [`OnBnClickedButtonEgpPlay`](../../symbols/78.md#sym-78522d7ca061a04e1f4afe386ed00515eae91a84)
- [L174–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L174-L190) `void CPageEGP::OnBnClickedButtonEgpSave()` → [`OnBnClickedButtonEgpSave`](../../symbols/4c.md#sym-4c1ad5d08782fc964a656ab6b35d385256e7acdc)

### CPageEGP::CPageEGP — [L15–22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L15-L22)

`CPageEGP::CPageEGP(LOGFONT logfont) : CPropertyPage(CPageEGP::IDD) , m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L19) **assignment_expression** `m_bDlgInit = FALSE`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L20) **assignment_expression** `m_pFont = new CFont()`
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L20) **new_expression** `new CFont()`
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L21) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageEGP::~CPageEGP — [L24–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L24-L27)

`CPageEGP::~CPageEGP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L26) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageEGP::DoDataExchange — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L29-L33)

`void CPageEGP::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L31) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L32) **call_expression** `DDX_Control(pDX, IDC_LIST_EFFECTS, m_List_Effect )`

### CPageEGP::OnInitDialog — [L45–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L45-L57)

`BOOL CPageEGP::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L47) **call_expression** `CPropertyPage::OnInitDialog()`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L48) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L49) **assignment_expression** `m_bDlgInit = TRUE`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52) **binary_expression** `m_List_Effect.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52) **binary_expression** `m_List_Effect.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52) **call_expression** `m_List_Effect.GetExtendedStyle()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52) **call_expression** `m_List_Effect.SetExtendedStyle ( m_List_Effect.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L53) **call_expression** `m_List_Effect.GetClientRect ( &rectCtrl )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L54) **binary_expression** `( 100* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L54) **binary_expression** `100* ( rectCtrl.right - rectCtrl.left )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L54) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L54) **call_expression** `m_List_Effect.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 100* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L56) **return_statement** `return TRUE;`

### CPageEGP::LoadFile — [L59–71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L59-L71)

`void CPageEGP::LoadFile( std::string strFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L61) **binary_expression** `strFile.size() <= 0`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L61) **call_expression** `strFile.size()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L61) **if_statement** `if ( strFile.size() <= 0 )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L61) **return_statement** `return;`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63) **call_expression** `CGameViewerView::GetView()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63) **call_expression** `CGameViewerView::GetView()->DataLoadEGP( strFile.c_str() )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63) **call_expression** `strFile.c_str()`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63) **init_declarator** `bLOAD = CGameViewerView::GetView()->DataLoadEGP( strFile.c_str() )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L64) **if_statement** `if ( bLOAD )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L66) **call_expression** `DataShow()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L68) **call_expression** `CDebugSet::MsgBox( "<string>", strFile.c_str() )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L68) **call_expression** `strFile.c_str()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L69) **call_expression** `DataReset()`

### CPageEGP::DataReset — [L73–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L73-L94)

`void CPageEGP::DataReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L75) **call_expression** `SetWin_Text( this, IDC_EDIT_FILENAME, "<string>" )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L76) **call_expression** `m_List_Effect.DeleteAllItems()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L78) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_PLAY, FALSE )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L79) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_DONE, FALSE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L80) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_END, FALSE )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L81) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_RENDPASS, FALSE )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L82) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_NEVERDIE, FALSE )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L83) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_EVENT, FALSE )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L84) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_AUTOAABBBOX, FALSE )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L85) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_NONE, FALSE )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L86) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETPOS, FALSE )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L87) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETID, FALSE )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L88) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_MOVE, FALSE )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L89) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETLINE, FALSE )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L90) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_AVERAGE, FALSE )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L91) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_SLOWFAST, FALSE )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L92) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_FASTSLOW, FALSE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L93) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_ACCELERATE, FALSE )`

### CPageEGP::DataShow — [L96–129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L96-L129)

`void CPageEGP::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L98) **call_expression** `CGameViewerView::GetView()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L98) **init_declarator** `* pData = CGameViewerView::GetView()->m_pEffSingle`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L99) **if_statement** `if ( !pData )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L99) **return_statement** `return;`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L99) **unary_expression** `!pData`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L101) **call_expression** `SetWin_Text( this, IDC_EDIT_FILENAME, pData->m_strFileName.c_str() )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L101) **call_expression** `pData->m_strFileName.c_str()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L102) **call_expression** `m_List_Effect.DeleteAllItems()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L104) **binary_expression** `pData->m_dwFlag&EFF_PLY_PLAY`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L104) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_PLAY, pData->m_dwFlag&EFF_PLY_PLAY )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L105) **binary_expression** `pData->m_dwFlag&EFF_PLY_DONE`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L105) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_DONE, pData->m_dwFlag&EFF_PLY_DONE )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L106) **binary_expression** `pData->m_dwFlag&EFF_PLY_END`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L106) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_END, pData->m_dwFlag&EFF_PLY_END )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L107) **binary_expression** `pData->m_dwFlag&EFF_PLY_RENDPASS`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L107) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_RENDPASS, pData->m_dwFlag&EFF_PLY_RENDPASS )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L108) **binary_expression** `pData->m_dwFlag&EFF_CFG_NEVERDIE`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L108) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_NEVERDIE, pData->m_dwFlag&EFF_CFG_NEVERDIE )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L109) **binary_expression** `pData->m_dwFlag&EFF_CFG_EVENT`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L109) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_EVENT, pData->m_dwFlag&EFF_CFG_EVENT )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L110) **binary_expression** `pData->m_dwFlag&EFF_CFG_AUTOAABBBOX`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L110) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_AUTOAABBBOX, pData->m_dwFlag&EFF_CFG_AUTOAABBBOX )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L111) **binary_expression** `pData->m_dwFlag&EFF_CFG_NONE`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L111) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_NONE, pData->m_dwFlag&EFF_CFG_NONE )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L112) **binary_expression** `pData->m_dwFlag&EFF_CFG_TARGETPOS`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L112) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETPOS, pData->m_dwFlag&EFF_CFG_TARGETPOS )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L113) **binary_expression** `pData->m_dwFlag&EFF_CFG_TARGETID`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L113) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETID, pData->m_dwFlag&EFF_CFG_TARGETID )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L114) **binary_expression** `pData->m_dwFlag&EFF_CFG_MOVE`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L114) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_MOVE, pData->m_dwFlag&EFF_CFG_MOVE )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L115) **binary_expression** `pData->m_dwFlag&EFF_CFG_TARGETLINE`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L115) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_TARGETLINE, pData->m_dwFlag&EFF_CFG_TARGETLINE )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L116) **binary_expression** `pData->m_dwFlag&EFF_CFG_AVERAGE`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L116) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_AVERAGE, pData->m_dwFlag&EFF_CFG_AVERAGE )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L117) **binary_expression** `pData->m_dwFlag&EFF_CFG_SLOWFAST`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L117) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_SLOWFAST, pData->m_dwFlag&EFF_CFG_SLOWFAST )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L118) **binary_expression** `pData->m_dwFlag&EFF_CFG_FASTSLOW`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L118) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_FASTSLOW, pData->m_dwFlag&EFF_CFG_FASTSLOW )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L119) **binary_expression** `pData->m_dwFlag&EFF_CFG_ACCEL`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L119) **call_expression** `SetWin_Check( this, IDC_CHECK_FLAG_ACCELERATE, pData->m_dwFlag&EFF_CFG_ACCEL )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L121) **call_expression** `m_List_Effect.SetRedraw( FALSE )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L123) **if_statement** `if ( pData->m_pEffSingleRoot )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L125) **call_expression** `ShowEffSingle( 0, pData->m_pEffSingleRoot )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L128) **call_expression** `m_List_Effect.SetRedraw( TRUE )`

### CPageEGP::ShowEffSingle — [L131–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L131-L144)

`int CPageEGP::ShowEffSingle( int nIndex, DxEffSingle* pSingle )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L133) **if_statement** `if ( !pSingle )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L133) **return_statement** `return 0;`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L133) **unary_expression** `!pSingle`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L135) **assignment_expression** `nIndex = m_List_Effect.InsertItem( nIndex, pSingle->GetName() )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L135) **call_expression** `m_List_Effect.InsertItem( nIndex, pSingle->GetName() )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L135) **call_expression** `pSingle->GetName()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L137) **if_statement** `if ( pSingle->m_pChild )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L138) **assignment_expression** `nIndex = ShowEffSingle( nIndex, pSingle->m_pChild )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L138) **call_expression** `ShowEffSingle( nIndex, pSingle->m_pChild )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L140) **if_statement** `if ( pSingle->m_pSibling )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L141) **assignment_expression** `nIndex = ShowEffSingle( nIndex, pSingle->m_pSibling )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L141) **call_expression** `ShowEffSingle( nIndex, pSingle->m_pSibling )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L143) **return_statement** `return nIndex;`

### CPageEGP::OnBnClickedButtonEgpLoad — [L146–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L146-L156)

`void CPageEGP::OnBnClickedButtonEgpLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L148) **init_declarator** `szFilter = "<string>"`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L149) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L149) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L151) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L151) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L151) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L152) **binary_expression** `dlg.DoModal() == IDOK`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L152) **call_expression** `dlg.DoModal()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L152) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154) **call_expression** `LoadFile( dlg.GetFileName().GetString() )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154) **call_expression** `dlg.GetFileName()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154) **call_expression** `dlg.GetFileName().GetString()`

### CPageEGP::OnBnClickedButtonEgpReload — [L158–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L158-L164)

`void CPageEGP::OnBnClickedButtonEgpReload()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L160) **call_expression** `CGameViewerView::GetView()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L160) **init_declarator** `* pData = CGameViewerView::GetView()->m_pEffSingle`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L161) **if_statement** `if ( !pData )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L161) **return_statement** `return;`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L161) **unary_expression** `!pData`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L163) **call_expression** `LoadFile( pData->m_strFileName.c_str() )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L163) **call_expression** `pData->m_strFileName.c_str()`

### CPageEGP::OnBnClickedButtonEgpPlay — [L166–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L166-L172)

`void CPageEGP::OnBnClickedButtonEgpPlay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L168) **call_expression** `CGameViewerView::GetView()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L168) **init_declarator** `* pData = CGameViewerView::GetView()->m_pEffSingle`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L169) **if_statement** `if ( !pData )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L169) **return_statement** `return;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L169) **unary_expression** `!pData`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L171) **call_expression** `pData->ReStartEff()`

### CPageEGP::OnBnClickedButtonEgpSave — [L174–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L174-L190)

`void CPageEGP::OnBnClickedButtonEgpSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L176) **init_declarator** `szFilter = "<string>"`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L177) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L177) **init_declarator** `dlg ( FALSE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L179) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L179) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L179) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L180) **binary_expression** `dlg.DoModal() == IDOK`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L180) **call_expression** `dlg.DoModal()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L180) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182) **call_expression** `CGameViewerView::GetView()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182) **call_expression** `CGameViewerView::GetView()->DataSaveEGP( dlg.GetPathName().GetString() )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182) **call_expression** `dlg.GetPathName()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182) **call_expression** `dlg.GetPathName().GetString()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182) **init_declarator** `bSAVE = CGameViewerView::GetView()->DataSaveEGP( dlg.GetPathName().GetString() )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L183) **if_statement** `if ( bSAVE )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185) **call_expression** `LoadFile( dlg.GetFileName().GetString() )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185) **call_expression** `dlg.GetFileName()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185) **call_expression** `dlg.GetFileName().GetString()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187) **call_expression** `CDebugSet::MsgBox( "<string>", dlg.GetPathName().GetString() )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187) **call_expression** `dlg.GetPathName()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187) **call_expression** `dlg.GetPathName().GetString()`

## Global, member initializer and inline expression evidence
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L13) **call_expression** `IMPLEMENT_DYNAMIC(CPageEGP, CPropertyPage)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L36) **call_expression** `BEGIN_MESSAGE_MAP(CPageEGP, CPropertyPage)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L37) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EGP_LOAD, OnBnClickedButtonEgpLoad)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L38) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EGP_RELOAD, OnBnClickedButtonEgpReload)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EGP_PLAY, OnBnClickedButtonEgpPlay)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EGP_SAVE, OnBnClickedButtonEgpSave)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L41) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L36)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L48)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L21)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L32)
- [`DataLoadEGP`](../../symbols/d5.md#sym-d592e43afd9eb59ad0bd9bc9af98fb6320de9468): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63)
- [`DataReset`](../../symbols/8c.md#sym-8c0ca49d4e95b040c93da30a8e53f0234ac517b5): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L69)
- [`DataSaveEGP`](../../symbols/4f.md#sym-4f8ddfa8c302fcd43b1fb5812be7921c958ae82d): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L66)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L76), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L102)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L31)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L152), [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L180)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L41)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L53)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L151), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L179)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L135)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L151), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L179)
- [`GetPathName`](../../symbols/68.md#sym-68d04294baac53aec263bf46d71a4d704160f05e): [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L98), [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L160), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L168), [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L182)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L13)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L54)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L135)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L154), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L163), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L185)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L68), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L187)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L40)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L47)
- [`ReStartEff`](../../symbols/63.md#sym-6327de5b6c53bbf274df3a0212c7882e16762d72): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L171)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L26)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L52)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L121), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L128)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L80), [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L81), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L82), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L83), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L84), [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L85), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L86), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L93), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L104), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L105), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L106), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L108), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L109), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L114), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L115), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L117), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L119)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L75), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L101)
- [`ShowEffSingle`](../../symbols/6d.md#sym-6d136fec97ff0b4e1638d01f0f3e4e79667f288b): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L125), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L138), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L141)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L63), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L68), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L101), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L163)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L61)

## Lexical fallback (review macro or parser coverage)
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L29) `void CPageEGP::DoDataExchange(CDataExchange* pDX)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L67) `}else{`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L131) `int CPageEGP::ShowEffSingle( int nIndex, DxEffSingle* pSingle )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageEGP.cpp#L186) `}else{`
