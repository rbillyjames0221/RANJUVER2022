# RanSource/GameViewer/PageCHF.cpp

Source: [RanSource/GameViewer/PageCHF.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp)

- Encoding: `utf-8-sig`; lines: 335
- Parsed function definitions: 22; syntax errors: 0
- Project membership: [RanSource/GameViewer/GameViewer.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameViewer/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L5) `GameViewer.h` — relative-exact: [RanSource/GameViewer/GameViewer.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewer.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L6) `PageCHF.h` — relative-exact: [RanSource/GameViewer/PageCHF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/GameViewer/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L9) `GameViewerView.h` — relative-exact: [RanSource/GameViewer/GameViewerView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/GameViewerView.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L10) `DxEffCharData.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L11) `DxEffSelfEffect.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffSelfEffect.h)

## Function list
- [L19–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L19-L26) `CPageCHF::CPageCHF(LOGFONT logfont) : CPropertyPage(CPageCHF::IDD) , m_pFont ( NULL )` → [`CPageCHF`](../../symbols/b2.md#sym-b2d02c8c4f0eb9e8143c37294d6bd0360fdafb14)
- [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L28-L31) `CPageCHF::~CPageCHF()` → [`~CPageCHF`](../../symbols/e7.md#sym-e7890f9267a29ff326a59b0a8228272083468703)
- [L33–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L33-L38) `void CPageCHF::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L58–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L58-L77) `BOOL CPageCHF::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L79–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L79-L89) `void CPageCHF::OnBnClickedButtonChfLoad()` → [`OnBnClickedButtonChfLoad`](../../symbols/00.md#sym-00c1cff0266663c6889618428e9b8afcd6118a44)
- [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L91-L94) `void CPageCHF::OnBnClickedButtonChfLoadM()` → [`OnBnClickedButtonChfLoadM`](../../symbols/ca.md#sym-ca00f84cbb20d48bde3e2c6f75a17a8415fae996)
- [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L96-L99) `void CPageCHF::OnBnClickedButtonChfLoadW()` → [`OnBnClickedButtonChfLoadW`](../../symbols/c7.md#sym-c7f278f2c0e41f0f4d28bd1a7686d6af9eae1a4c)
- [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L101-L107) `void CPageCHF::OnBnClickedButtonChfReload()` → [`OnBnClickedButtonChfReload`](../../symbols/3c.md#sym-3c39f9ca2d63cdb2bfe1bc0ad32a9e66827640d9)
- [L109–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L109-L121) `void CPageCHF::LoadFile( std::string strFile )` → [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e)
- [L123–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L123-L132) `void CPageCHF::PlayAnim()` → [`PlayAnim`](../../symbols/f8.md#sym-f89d6d0f20de2f8f794ce52941cafb0680c47e1e)
- [L134–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L134-L140) `void CPageCHF::DataReset()` → [`DataReset`](../../symbols/8c.md#sym-8c0ca49d4e95b040c93da30a8e53f0234ac517b5)
- [L142–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L142-L151) `void CPageCHF::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L153–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L153-L180) `void CPageCHF::DataShowAnim()` → [`DataShowAnim`](../../symbols/b3.md#sym-b39a09d887b2b54e66b94b690189d0ac753dcea2)
- [L182–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L182-L216) `void CPageCHF::DataShowPiece()` → [`DataShowPiece`](../../symbols/c7.md#sym-c79164c312f7908614c57b6d4b9d8187fce7cc20)
- [L218–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L218-L228) `void CPageCHF::OnBnClickedButtonPieceReset()` → [`OnBnClickedButtonPieceReset`](../../symbols/69.md#sym-69db1c074123d9102876df603189d573596166dd)
- [L230–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L230-L244) `void CPageCHF::OnBnClickedButtonPieceCps()` → [`OnBnClickedButtonPieceCps`](../../symbols/4a.md#sym-4ac58478e4cdd9f7f014c2fead657e7dc7508236)
- [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L246-L249) `void CPageCHF::OnBnClickedButtonAnimPlay()` → [`OnBnClickedButtonAnimPlay`](../../symbols/20.md#sym-2083b6586ef7140176f40a92ee640748bdb344c4)
- [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L251-L258) `void CPageCHF::OnNMDblclkListAnim(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListAnim`](../../symbols/b7.md#sym-b7b40c9ae7bb5dd2db75d94e3f0e56032ff93496)
- [L260–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L260-L273) `void CPageCHF::OnBnClickedButtonPieceEffskin()` → [`OnBnClickedButtonPieceEffskin`](../../symbols/fd.md#sym-fde4e700fee2a1ba2da631e6e7554247b005bc10)
- [L275–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L275-L294) `void CPageCHF::OnBnClickedButtonAbf()` → [`OnBnClickedButtonAbf`](../../symbols/df.md#sym-df8e29a6d855d55b73cd958ffec003db874887c3)
- [L297–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L297-L310) `void CPageCHF::OnBnClickedButtonPieceEffskinChf()` → [`OnBnClickedButtonPieceEffskinChf`](../../symbols/d5.md#sym-d54a52536c56407ef5eeb7124652b5bce95cf85a)
- [L312–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L312-L332) `void CPageCHF::OnBnClickedButtonPieceVcf()` → [`OnBnClickedButtonPieceVcf`](../../symbols/d8.md#sym-d8878d088826c4bfd4915f059ff2af7307fe9afe)

### CPageCHF::CPageCHF — [L19–26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L19-L26)

`CPageCHF::CPageCHF(LOGFONT logfont) : CPropertyPage(CPageCHF::IDD) , m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L23) **assignment_expression** `m_bDlgInit = FALSE`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L24) **assignment_expression** `m_pFont = new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L24) **new_expression** `new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L25) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageCHF::~CPageCHF — [L28–31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L28-L31)

`CPageCHF::~CPageCHF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L30) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageCHF::DoDataExchange — [L33–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L33-L38)

`void CPageCHF::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L35) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L36) **call_expression** `DDX_Control(pDX, IDC_LIST_ANIM, m_List_Anim )`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L37) **call_expression** `DDX_Control(pDX, IDC_LIST_PIECE, m_List_Piece )`

### CPageCHF::OnInitDialog — [L58–77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L58-L77)

`BOOL CPageCHF::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L60) **call_expression** `CPropertyPage::OnInitDialog()`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L61) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L62) **assignment_expression** `m_bDlgInit = TRUE`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65) **call_expression** `m_List_Anim.GetExtendedStyle()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65) **call_expression** `m_List_Anim.SetExtendedStyle ( m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L66) **call_expression** `m_List_Anim.GetClientRect ( &rectCtrl )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L67) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L67) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L67) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L67) **call_expression** `m_List_Anim.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L68) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L68) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L68) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L68) **call_expression** `m_List_Anim.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L69) **binary_expression** `( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L69) **binary_expression** `25* ( rectCtrl.right - rectCtrl.left )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L69) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L69) **call_expression** `m_List_Anim.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71) **call_expression** `m_List_Piece.GetExtendedStyle()`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71) **call_expression** `m_List_Piece.SetExtendedStyle ( m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L72) **call_expression** `m_List_Piece.GetClientRect ( &rectCtrl )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L73) **binary_expression** `( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L73) **binary_expression** `40* ( rectCtrl.right - rectCtrl.left )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L73) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L73) **call_expression** `m_List_Piece.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L74) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L74) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L74) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L74) **call_expression** `m_List_Piece.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L76) **return_statement** `return TRUE;`

### CPageCHF::OnBnClickedButtonChfLoad — [L79–89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L79-L89)

`void CPageCHF::OnBnClickedButtonChfLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L81) **init_declarator** `szFilter = "<string>"`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L82) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L82) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L84) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinCharDataContainer::GetInstance().GetPath ()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L84) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L84) **call_expression** `DxSkinCharDataContainer::GetInstance().GetPath ()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L85) **binary_expression** `dlg.DoModal() == IDOK`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L85) **call_expression** `dlg.DoModal()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L85) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87) **call_expression** `LoadFile( dlg.GetFileName().GetString() )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87) **call_expression** `dlg.GetFileName()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87) **call_expression** `dlg.GetFileName().GetString()`

### CPageCHF::OnBnClickedButtonChfLoadM — [L91–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L91-L94)

`void CPageCHF::OnBnClickedButtonChfLoadM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L93) **call_expression** `LoadFile( "<string>" )`

### CPageCHF::OnBnClickedButtonChfLoadW — [L96–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L96-L99)

`void CPageCHF::OnBnClickedButtonChfLoadW()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L98) **call_expression** `LoadFile( "<string>" )`

### CPageCHF::OnBnClickedButtonChfReload — [L101–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L101-L107)

`void CPageCHF::OnBnClickedButtonChfReload()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L103) **call_expression** `CGameViewerView::GetView()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L103) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L104) **if_statement** `if ( !pData )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L104) **return_statement** `return;`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L104) **unary_expression** `!pData`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L106) **call_expression** `LoadFile( pData->GetFileName() )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L106) **call_expression** `pData->GetFileName()`

### CPageCHF::LoadFile — [L109–121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L109-L121)

`void CPageCHF::LoadFile( std::string strFile )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L111) **binary_expression** `strFile.size() <= 0`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L111) **call_expression** `strFile.size()`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L111) **if_statement** `if ( strFile.size() <= 0 )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L111) **return_statement** `return;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113) **call_expression** `CGameViewerView::GetView()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113) **call_expression** `CGameViewerView::GetView()->DataLoadCHF( strFile.c_str() )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113) **call_expression** `strFile.c_str()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113) **init_declarator** `bLOAD = CGameViewerView::GetView()->DataLoadCHF( strFile.c_str() )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L114) **if_statement** `if ( bLOAD )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L116) **call_expression** `DataShow()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L118) **call_expression** `CDebugSet::MsgBox( "<string>", strFile.c_str() )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L118) **call_expression** `strFile.c_str()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L119) **call_expression** `DataReset()`

### CPageCHF::PlayAnim — [L123–132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L123-L132)

`void CPageCHF::PlayAnim()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L125) **call_expression** `CGameViewerView::GetView()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L125) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L126) **if_statement** `if ( !pData )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L126) **return_statement** `return;`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L126) **unary_expression** `!pData`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L128) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L128) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L128) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L129) **binary_expression** `nSelect == -1`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L129) **if_statement** `if( nSelect == -1 )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L129) **return_statement** `return;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L130) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L130) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L131) **call_expression** `pData->SELECTANI( str.c_str() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L131) **call_expression** `str.c_str()`

### CPageCHF::DataReset — [L134–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L134-L140)

`void CPageCHF::DataReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L136) **call_expression** `SetWin_Text( this, IDC_EDIT_FILENAME, "<string>" )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L138) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L139) **call_expression** `m_List_Piece.DeleteAllItems()`

### CPageCHF::DataShow — [L142–151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L142-L151)

`void CPageCHF::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L144) **call_expression** `CGameViewerView::GetView()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L144) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L145) **if_statement** `if ( !pData )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L145) **return_statement** `return;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L145) **unary_expression** `!pData`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L147) **call_expression** `SetWin_Text( this, IDC_EDIT_FILENAME, pData->GetFileName() )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L147) **call_expression** `pData->GetFileName()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L149) **call_expression** `DataShowAnim()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L150) **call_expression** `DataShowPiece()`

### CPageCHF::DataShowAnim — [L153–180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L153-L180)

`void CPageCHF::DataShowAnim()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L155) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L157) **call_expression** `CGameViewerView::GetView()`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L157) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L158) **if_statement** `if ( !pData )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L158) **return_statement** `return;`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L158) **unary_expression** `!pData`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L160) **call_expression** `m_List_Anim.SetRedraw( FALSE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L162) **call_expression** `pData->GetAniList ()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L162) **init_declarator** `vecAnim = pData->GetAniList ()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **binary_expression** `i<(int)vecAnim.size()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **call_expression** `vecAnim.size()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **cast_expression** `(int)vecAnim.size()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **for_statement** `for ( int i= 0; i<(int)vecAnim.size(); ++ i )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **init_declarator** `i= 0`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163) **update_expression** `++ i`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L166) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L167) **call_expression** `m_List_Anim.InsertItem( i, szTempChar )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L169) **call_expression** `sprintf( szTempChar, "<string>", vecAnim[i]->pAnimCont->m_szName )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L170) **call_expression** `m_List_Anim.SetItemText( i, 1, szTempChar )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L172) **init_declarator** `emMain = vecAnim[i]->pAnimCont->m_MainType`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L173) **init_declarator** `emSub = vecAnim[i]->pAnimCont->m_SubType`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L175) **call_expression** `sprintf( szTempChar, "<string>", emMain, emSub )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L176) **call_expression** `m_List_Anim.SetItemText( i, 2, szTempChar )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L179) **call_expression** `m_List_Anim.SetRedraw( TRUE )`

### CPageCHF::DataShowPiece — [L182–216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L182-L216)

`void CPageCHF::DataShowPiece()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L184) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L186) **call_expression** `CGameViewerView::GetView()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L186) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L187) **if_statement** `if ( !pData )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L187) **return_statement** `return;`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L187) **unary_expression** `!pData`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L189) **call_expression** `m_List_Piece.SetRedraw( FALSE )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L191) **binary_expression** `i<PIECE_SIZE`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L191) **for_statement** `for ( int i= 0; i<PIECE_SIZE; ++ i )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L191) **init_declarator** `i= 0`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L191) **update_expression** `++ i`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L193) **call_expression** `m_List_Piece.InsertItem( i, SKINTYPE_STRING::m_szPIECETYPE[i] )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L196) **binary_expression** `i == PIECE_VEHICLE`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L196) **if_statement** `if ( i == PIECE_VEHICLE )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L198) **call_expression** `pData->GetVehicle()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L198) **if_statement** `if ( pData->GetVehicle() )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200) **call_expression** `m_List_Piece.SetItemText( i, 1, pData->GetVehicle()->GetFileName() )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200) **call_expression** `pData->GetVehicle()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200) **call_expression** `pData->GetVehicle()->GetFileName()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L201) **continue_statement** `continue;`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L205) **call_expression** `pData->GetAttBone(i)`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L205) **if_statement** `if ( pData->GetAttBone(i) )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207) **call_expression** `m_List_Piece.SetItemText( i, 1, pData->GetAttBone(i)->GetFileName() )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207) **call_expression** `pData->GetAttBone(i)`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207) **call_expression** `pData->GetAttBone(i)->GetFileName()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L209) **call_expression** `pData->GetPiece(i)`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L209) **if_statement** `if ( pData->GetPiece(i) )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211) **call_expression** `m_List_Piece.SetItemText( i, 1, pData->GetPiece(i)->GetFileName() )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211) **call_expression** `pData->GetPiece(i)`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211) **call_expression** `pData->GetPiece(i)->GetFileName()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L215) **call_expression** `m_List_Piece.SetRedraw( TRUE )`

### CPageCHF::OnBnClickedButtonPieceReset — [L218–228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L218-L228)

`void CPageCHF::OnBnClickedButtonPieceReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L220) **call_expression** `CGameViewerView::GetView()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L220) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L221) **if_statement** `if ( !pData )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L221) **return_statement** `return;`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L221) **unary_expression** `!pData`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L223) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L223) **call_expression** `m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L223) **init_declarator** `nSelect = m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L224) **binary_expression** `nSelect == -1`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L224) **if_statement** `if( nSelect == -1 )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L224) **return_statement** `return;`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L225) **call_expression** `pData->ResetPiece( nSelect )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L227) **call_expression** `DataShowPiece()`

### CPageCHF::OnBnClickedButtonPieceCps — [L230–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L230-L244)

`void CPageCHF::OnBnClickedButtonPieceCps()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L232) **call_expression** `CGameViewerView::GetView()`
- [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L232) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L233) **if_statement** `if ( !pData )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L233) **return_statement** `return;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L233) **unary_expression** `!pData`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L235) **init_declarator** `szFilterInput = "<string>"`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L236) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L236) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L237) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxSkinPieceContainer::GetInstance().GetPath()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L237) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L237) **call_expression** `DxSkinPieceContainer::GetInstance().GetPath()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L238) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L238) **call_expression** `dlgInput.DoModal()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L238) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L238) **return_statement** `return;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L240) **call_expression** `dlgInput.GetFileName()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L240) **init_declarator** `strFILE = dlgInput.GetFileName()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241) **call_expression** `CGameViewerView::GetView()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241) **call_expression** `CGameViewerView::GetView()->Get3DDevice()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241) **call_expression** `pData->SetPiece ( strFILE.c_str(), CGameViewerView::GetView()->Get3DDevice(), FG_MUSTNEWLOAD, 0, TRUE )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241) **call_expression** `strFILE.c_str()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L243) **call_expression** `DataShowPiece()`

### CPageCHF::OnBnClickedButtonAnimPlay — [L246–249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L246-L249)

`void CPageCHF::OnBnClickedButtonAnimPlay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L248) **call_expression** `PlayAnim()`

### CPageCHF::OnNMDblclkListAnim — [L251–258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L251-L258)

`void CPageCHF::OnNMDblclkListAnim(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L253) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L253) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L255) **assignment_expression** `*pResult = 0`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L257) **call_expression** `PlayAnim()`

### CPageCHF::OnBnClickedButtonPieceEffskin — [L260–273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L260-L273)

`void CPageCHF::OnBnClickedButtonPieceEffskin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L262) **call_expression** `CGameViewerView::GetView()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L262) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L263) **if_statement** `if ( !pData )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L263) **return_statement** `return;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L263) **unary_expression** `!pData`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L265) **init_declarator** `szFilter = "<string>"`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L266) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L266) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L267) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L267) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L267) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L268) **binary_expression** `dlg.DoModal() == IDOK`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L268) **call_expression** `dlg.DoModal()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L268) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L270) **init_declarator** `vDIR( 0.0f, 0.0f, 0.0f)`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271) **call_expression** `DxEffcharDataMan::GetInstance().PutPassiveEffect( pData, dlg.GetFileName(), &vDIR )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271) **call_expression** `dlg.GetFileName()`

### CPageCHF::OnBnClickedButtonAbf — [L275–294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L275-L294)

`void CPageCHF::OnBnClickedButtonAbf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L278) **call_expression** `CGameViewerView::GetView()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L278) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L279) **if_statement** `if ( !pData )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L279) **return_statement** `return;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L279) **unary_expression** `!pData`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L281) **init_declarator** `szFilter = "<string>"`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L282) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L282) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L283) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxAttBoneLinkContainer::GetInstance().GetPath ()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L283) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L283) **call_expression** `DxAttBoneLinkContainer::GetInstance().GetPath ()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L284) **binary_expression** `dlg.DoModal() == IDOK`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L284) **call_expression** `dlg.DoModal()`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L284) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L286) **call_expression** `dlg.GetFileName()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L286) **call_expression** `dlg.GetFileName().GetString()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L286) **init_declarator** `strFile = dlg.GetFileName().GetString()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **call_expression** `CGameViewerView::GetView()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **call_expression** `CGameViewerView::GetView()->Get3DDevice()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **call_expression** `DxAttBoneLinkContainer::GetInstance().LoadData( strFile.c_str(), CGameViewerView::GetView()->Get3DDevice(), TRUE )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **call_expression** `strFile.c_str()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287) **init_declarator** `* pBoneLink = DxAttBoneLinkContainer::GetInstance().LoadData( strFile.c_str(), CGameViewerView::GetView()->Get3DDevice(), TRUE )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L288) **if_statement** `if ( pBoneLink )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290) **call_expression** `CGameViewerView::GetView()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290) **call_expression** `CGameViewerView::GetView()->Get3DDevice()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290) **call_expression** `pData->SetAttBone( pBoneLink, CGameViewerView::GetView()->Get3DDevice(), 0, 0, TRUE, "<string>" )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L291) **call_expression** `DataShow()`

### CPageCHF::OnBnClickedButtonPieceEffskinChf — [L297–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L297-L310)

`void CPageCHF::OnBnClickedButtonPieceEffskinChf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L300) **call_expression** `CGameViewerView::GetView()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L300) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L301) **if_statement** `if ( !pData )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L301) **return_statement** `return;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L301) **unary_expression** `!pData`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L303) **init_declarator** `szFilter = "<string>"`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L304) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L304) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L305) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSelfEffectMan::GetInstance().GetPath ()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L305) **call_expression** `DxEffSelfEffectMan::GetInstance()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L305) **call_expression** `DxEffSelfEffectMan::GetInstance().GetPath ()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L306) **binary_expression** `dlg.DoModal() == IDOK`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L306) **call_expression** `dlg.DoModal()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L306) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308) **call_expression** `DxEffSelfEffectMan::GetInstance()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308) **call_expression** `DxEffSelfEffectMan::GetInstance().PutEffect( pData, dlg.GetFileName() )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308) **call_expression** `dlg.GetFileName()`

### CPageCHF::OnBnClickedButtonPieceVcf — [L312–332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L312-L332)

`void CPageCHF::OnBnClickedButtonPieceVcf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L315) **call_expression** `CGameViewerView::GetView()`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L315) **init_declarator** `* pData = CGameViewerView::GetView()->m_pSkinChar`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L316) **if_statement** `if ( !pData )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L316) **return_statement** `return;`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L316) **unary_expression** `!pData`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L318) **init_declarator** `szFilter = "<string>"`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L319) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L319) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L321) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxVehicleDataContainer::GetInstance().GetPath ()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L321) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L321) **call_expression** `DxVehicleDataContainer::GetInstance().GetPath ()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L322) **binary_expression** `dlg.DoModal() == IDOK`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L322) **call_expression** `dlg.DoModal()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L322) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L324) **call_expression** `dlg.GetFileName()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L324) **call_expression** `dlg.GetFileName().GetString()`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L324) **init_declarator** `strFile = dlg.GetFileName().GetString()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **call_expression** `CGameViewerView::GetView()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **call_expression** `CGameViewerView::GetView()->Get3DDevice()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **call_expression** `DxVehicleDataContainer::GetInstance().LoadData( strFile.c_str(), CGameViewerView::GetView()->Get3DDevice(), TRUE )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **call_expression** `strFile.c_str()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325) **init_declarator** `* pVehicle = DxVehicleDataContainer::GetInstance().LoadData( strFile.c_str(), CGameViewerView::GetView()->Get3DDevice(), TRUE )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L326) **if_statement** `if ( pVehicle )`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328) **call_expression** `CGameViewerView::GetView()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328) **call_expression** `CGameViewerView::GetView()->Get3DDevice()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328) **call_expression** `pData->SetVehicle( pVehicle, CGameViewerView::GetView()->Get3DDevice(), 0, 0, TRUE, "<string>" )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L329) **call_expression** `DataShow()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CPageCHF, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L41) **call_expression** `BEGIN_MESSAGE_MAP(CPageCHF, CPropertyPage)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_LOAD, OnBnClickedButtonChfLoad)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_LOAD_M, OnBnClickedButtonChfLoadM)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_LOAD_W, OnBnClickedButtonChfLoadW)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_RELOAD, OnBnClickedButtonChfReload)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PIECE_RESET, OnBnClickedButtonPieceReset)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PIECE_CPS, OnBnClickedButtonPieceCps)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ANIM_PLAY, OnBnClickedButtonAnimPlay)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L49) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_ANIM, OnNMDblclkListAnim)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PIECE_EFFSKIN, OnBnClickedButtonPieceEffskin)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ABF, OnBnClickedButtonAbf)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PIECE_EFFSKIN_CHF, OnBnClickedButtonPieceEffskinChf)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PIECE_VCF, OnBnClickedButtonPieceVcf)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L54) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L41)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L61)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L25)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L36), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L37)
- [`DataLoadCHF`](../../symbols/5c.md#sym-5cebd76a2107f67feb605fb6a89d10adf4e70f9d): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113)
- [`DataReset`](../../symbols/8c.md#sym-8c0ca49d4e95b040c93da30a8e53f0234ac517b5): [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L119)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L116), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L291), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L329)
- [`DataShowAnim`](../../symbols/b3.md#sym-b39a09d887b2b54e66b94b690189d0ac753dcea2): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L149)
- [`DataShowPiece`](../../symbols/c7.md#sym-c79164c312f7908614c57b6d4b9d8187fce7cc20): [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L150), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L227), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L243)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L138), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L139), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L155), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L184)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L35)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L85), [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L238), [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L268), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L284), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L306), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L322)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L54)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328)
- [`GetAniList`](../../symbols/c0.md#sym-c03c56d41eb503c9ef4f869c2125b8abc03c7401): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L162)
- [`GetAttBone`](../../symbols/48.md#sym-487fce0d4a92e2609bbc3d83cf3e358992b86506): [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L205), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L66), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L72)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L106), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L147), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L240), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L286), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L324)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L84), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L237), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L267), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L283), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L305), [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L321), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325)
- [`GetItemText`](../../symbols/e5.md#sym-e5b29e75da17bdaf7a1357693e67a660f2dd093c): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L130)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L128), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L223)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L84), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L237), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L267), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L283), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L305), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L321)
- [`GetPiece`](../../symbols/a4.md#sym-a4b742e33a9a00e8b4cffc8eeab1d9e115230f51): [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L209), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L286), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L324)
- [`GetVehicle`](../../symbols/74.md#sym-74073f053ae7e4152ab5d95b64a54afc2bc24183): [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L198), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L103), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L125), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L144), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L157), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L186), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L220), [L232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L232), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241), [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L262), [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L278), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287), [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L300), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L315), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L17)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L69), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L74)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L167), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L193)
- [`LoadData`](../../symbols/ec.md#sym-ecda812efd80d328510e3dd298bdb0f6c99e3f94): [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L87), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L93), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L98), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L106)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L118)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L43), [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L44), [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L45), [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L48), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L52), [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L53)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L49)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L60)
- [`PlayAnim`](../../symbols/f8.md#sym-f89d6d0f20de2f8f794ce52941cafb0680c47e1e): [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L248), [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L257)
- [`PutEffect`](../../symbols/c0.md#sym-c07d64d5073307c4842852367bb3447d1560c075): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L308)
- [`PutPassiveEffect`](../../symbols/42.md#sym-422e5f869dc0e4c56b5b076636a3be18462faeb9): [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L271)
- [`ResetPiece`](../../symbols/44.md#sym-445bf78a2eff0206c7aabcd8ccddc773ce74e1b0): [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L225)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L30)
- [`SELECTANI`](../../symbols/a8.md#sym-a8613753e99ea9d34c920c8cbb75a1f1a935d1b7): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L131)
- [`SetAttBone`](../../symbols/b6.md#sym-b6dd2e010166afc44dcd9bb67ef4da2c0cf3f900): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L290)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L65), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L71)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L170), [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L176), [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L200), [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L207), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L211)
- [`SetPiece`](../../symbols/55.md#sym-55fc0fd4486560dcb3cf80ca147f1f27157d690f): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L160), [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L179), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L189), [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L215)
- [`SetVehicle`](../../symbols/f1.md#sym-f12b147f1dedac272de613e2d2d6b007af6149a5): [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L328)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L136), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L147)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L113), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L118), [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L131), [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L241), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L287), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L325)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L253)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L111), [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L163)
- [`sprintf`](../../symbols/28.md#sym-28e7617692334dfe7e5fa6201d64cc35b4288116): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L166), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L169), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L175)

## Lexical fallback (review macro or parser coverage)
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L33) `void CPageCHF::DoDataExchange(CDataExchange* pDX)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L117) `}else{`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameViewer/PageCHF.cpp#L251) `void CPageCHF::OnNMDblclkListAnim(NMHDR *pNMHDR, LRESULT *pResult)`
