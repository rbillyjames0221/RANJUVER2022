# RanSource/EditorSkinChar/PageCHF.cpp — part 1

[Back to file index](PageCHF.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L5) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L6) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L7) `PageCHF.h` — relative-exact: [RanSource/EditorSkinChar/PageCHF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinChar/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L10) `DxSkinDataDummy.h` — basename-candidate: [RanSource/Lib_Engine/Meshs/DxSkinDataDummy.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/Meshs/DxSkinDataDummy.h)


## Function list
- [L16–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L16-L25) `CPageCHF::CPageCHF(LOGFONT logfont) : CPropertyPage(CPageCHF::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )` → [`CPageCHF`](../../symbols/b2.md#sym-b2d02c8c4f0eb9e8143c37294d6bd0360fdafb14)
- [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L27-L30) `CPageCHF::~CPageCHF()` → [`~CPageCHF`](../../symbols/e7.md#sym-e7890f9267a29ff326a59b0a8228272083468703)
- [L32–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L32-L37) `void CPageCHF::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L62–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L62-L83) `BOOL CPageCHF::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L85–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L85-L94) `void CPageCHF::OnBnClickedButtonChfNew()` → [`OnBnClickedButtonChfNew`](../../symbols/91.md#sym-9130eda485fecc97839974623ec4e02dc95accd8)
- [L96–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L96-L112) `void CPageCHF::OnBnClickedButtonChfLoad()` → [`OnBnClickedButtonChfLoad`](../../symbols/00.md#sym-00c1cff0266663c6889618428e9b8afcd6118a44)
- [L114–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L114-L141) `void CPageCHF::OnBnClickedButtonChfSave()` → [`OnBnClickedButtonChfSave`](../../symbols/85.md#sym-8582c88bc7504e0c00499bb1b97e828bb9621178)
- [L143–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L143-L194) `void CPageCHF::OnBnClickedButtonChfTest()` → [`OnBnClickedButtonChfTest`](../../symbols/10.md#sym-1076b7f278784a64f10101faeaeac4f394576994)
- [L196–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L196-L212) `void CPageCHF::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L214–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L214-L227) `void CPageCHF::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L229–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L229-L250) `void CPageCHF::DataShowAnim()` → [`DataShowAnim`](../../symbols/b3.md#sym-b39a09d887b2b54e66b94b690189d0ac753dcea2)
- [L252–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L252-L275) `void CPageCHF::DataShowPiece()` → [`DataShowPiece`](../../symbols/c7.md#sym-c79164c312f7908614c57b6d4b9d8187fce7cc20)
- [L277–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L277-L290) `void CPageCHF::ResetAnimation()` → [`ResetAnimation`](../../symbols/4a.md#sym-4a9bf6b44e4eac169dacf2a30f536e67b8a679a0)
- [L292–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L292-L357) `void CPageCHF::OnBnClickedButtonChfPieceCps()` → [`OnBnClickedButtonChfPieceCps`](../../symbols/63.md#sym-635389737f933a6b46b0caffd32e4f066af9b270)
- [L359–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L359-L371) `void CPageCHF::OnBnClickedButtonChfPieceReset()` → [`OnBnClickedButtonChfPieceReset`](../../symbols/c2.md#sym-c286159a3148a9f085c2ed6f8ea76f63cb9ebf37)
- [L373–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L373-L383) `void CPageCHF::OnBnClickedButtonChfAnimPlay()` → [`OnBnClickedButtonChfAnimPlay`](../../symbols/f6.md#sym-f642a096e8e4fc2c798f6e62ec35c2fe39ce5f09)
- [L385–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L385-L391) `void CPageCHF::OnBnClickedButtonChfAnimStop()` → [`OnBnClickedButtonChfAnimStop`](../../symbols/49.md#sym-496cc2d53a4d6c43f3e7d2731864b344625adcea)
- [L393–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L393-L447) `void CPageCHF::OnBnClickedButtonChfAnimAddcfg()` → [`OnBnClickedButtonChfAnimAddcfg`](../../symbols/fa.md#sym-fa75b6a1406b9f0a0f9ec272014083c4d0654bba)
- [L449–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L449-L468) `void CPageCHF::OnBnClickedButtonChfAnimDelete()` → [`OnBnClickedButtonChfAnimDelete`](../../symbols/63.md#sym-63d9083417618f6d5aa29419a31cab2df25a2f51)
- [L470–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L470-L495) `void CPageCHF::OnBnClickedButtonChfAnimClear()` → [`OnBnClickedButtonChfAnimClear`](../../symbols/12.md#sym-12b0888a2baec18fc35917e9821c6aa689cd6887)
- [L497–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L497-L535) `void CPageCHF::OnBnClickedButtonChfSkeleton()` → [`OnBnClickedButtonChfSkeleton`](../../symbols/41.md#sym-41c4ace99fe0616fbd04a4f0469c59aeeed972e8)
- [L537–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L537-L551) `void CPageCHF::OnBnClickedButtonChfApply()` → [`OnBnClickedButtonChfApply`](../../symbols/07.md#sym-07f898dac9a23858ad2ac8975dd27d9a47aebcc4)
- [L554–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L554-L568) `void CPageCHF::OnNMDblclkListChfAnim(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListChfAnim`](../../symbols/c6.md#sym-c6f9fbea9454f593ae4238663ccc8e753d59bcab)
- [L571–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L571-L604) `void CPageCHF::OnBnClickedButtonChfPieceAbl()` → [`OnBnClickedButtonChfPieceAbl`](../../symbols/d2.md#sym-d21666df23757ba3d4fef5da5d9c312f7cbffccb)
- [L606–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L606-L651) `void CPageCHF::OnBnClickedButtonAniInsertChf()` → [`OnBnClickedButtonAniInsertChf`](../../symbols/15.md#sym-15909a7c915d55483e8818b5d38d8be81cab7c3b)
- [L654–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L654-L687) `void CPageCHF::OnBnClickedButtonChfPieceVcf()` → [`OnBnClickedButtonChfPieceVcf`](../../symbols/c0.md#sym-c01db648fc50d823ee88a295534a3ad489da5207)


### CPageCHF::CPageCHF — [L16–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L16-L25)

`CPageCHF::CPageCHF(LOGFONT logfont) : CPropertyPage(CPageCHF::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L22) **assignment_expression** `m_bDlgInit = FALSE`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L23) **assignment_expression** `m_pFont = new CFont()`
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L23) **new_expression** `new CFont()`
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L24) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`


### CPageCHF::~CPageCHF — [L27–30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L27-L30)

`CPageCHF::~CPageCHF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L29) **call_expression** `SAFE_DELETE( m_pFont )`


### CPageCHF::DoDataExchange — [L32–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L32-L37)

`void CPageCHF::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L34) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L35) **call_expression** `DDX_Control(pDX, IDC_LIST_CHF_ANIM, m_List_Anim )`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L36) **call_expression** `DDX_Control(pDX, IDC_LIST_CHF_PIECE, m_List_Piece )`


### CPageCHF::OnInitDialog — [L62–83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L62-L83)

`BOOL CPageCHF::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L64) **call_expression** `CPropertyPage::OnInitDialog()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L65) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L66) **assignment_expression** `m_bDlgInit = TRUE`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L69) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L69) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L69) **call_expression** `m_List_Anim.GetExtendedStyle()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L69) **call_expression** `m_List_Anim.SetExtendedStyle ( m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L70) **call_expression** `m_List_Anim.GetClientRect ( &rectCtrl )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L71) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L71) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L71) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L71) **call_expression** `m_List_Anim.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L72) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L72) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L72) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L72) **call_expression** `m_List_Anim.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L73) **binary_expression** `( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L73) **binary_expression** `25* ( rectCtrl.right - rectCtrl.left )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L73) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L73) **call_expression** `m_List_Anim.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L75) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L75) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L75) **call_expression** `m_List_Piece.GetExtendedStyle()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L75) **call_expression** `m_List_Piece.SetExtendedStyle ( m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L76) **call_expression** `m_List_Piece.GetClientRect ( &rectCtrl )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L77) **binary_expression** `( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L77) **binary_expression** `40* ( rectCtrl.right - rectCtrl.left )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L77) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L77) **call_expression** `m_List_Piece.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L78) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L78) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L78) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L78) **call_expression** `m_List_Piece.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L80) **call_expression** `ResetTool()`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L82) **return_statement** `return TRUE;`


### CPageCHF::OnBnClickedButtonChfNew — [L85–94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L85-L94)

`void CPageCHF::OnBnClickedButtonChfNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L87) **call_expression** `CEditorSkinCharView::GetView()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L87) **call_expression** `CEditorSkinCharView::GetView()->CHFNew()`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L89) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pSkinChar`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L89) **call_expression** `CEditorSkinCharView::GetView()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L90) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pSkinCharData`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L90) **call_expression** `CEditorSkinCharView::GetView()`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L92) **binary_expression** `m_pSkin && m_pData`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L92) **if_statement** `if ( m_pSkin && m_pData )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L93) **call_expression** `DataShow()`


### CPageCHF::OnBnClickedButtonChfLoad — [L96–112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L96-L112)

`void CPageCHF::OnBnClickedButtonChfLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L98) **init_declarator** `szFilter = "<string>"`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L99) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L99) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L100) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinCharDataContainer::GetInstance().GetPath()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L100) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L100) **call_expression** `DxSkinCharDataContainer::GetInstance().GetPath()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L101) **binary_expression** `dlg.DoModal() != IDOK`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L101) **call_expression** `dlg.DoModal()`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L101) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L101) **return_statement** `return;`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L103) **call_expression** `CEditorSkinCharView::GetView()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L103) **call_expression** `CEditorSkinCharView::GetView()->CHFLoad( dlg.GetFileName().GetString() )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L103) **call_expression** `dlg.GetFileName()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L103) **call_expression** `dlg.GetFileName().GetString()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L103) **init_declarator** `bOK = CEditorSkinCharView::GetView()->CHFLoad( dlg.GetFileName().GetString() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L104) **if_statement** `if ( bOK )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L106) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pSkinChar`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L106) **call_expression** `CEditorSkinCharView::GetView()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L107) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pSkinCharData`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L107) **call_expression** `CEditorSkinCharView::GetView()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L109) **binary_expression** `m_pSkin && m_pData`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L109) **if_statement** `if ( m_pSkin && m_pData )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L110) **call_expression** `DataShow()`


### CPageCHF::OnBnClickedButtonChfSave — [L114–141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L114-L141)

`void CPageCHF::OnBnClickedButtonChfSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L116) **if_statement** `if( !m_pData )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L116) **return_statement** `return;`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L116) **unary_expression** `!m_pData`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L118) **call_expression** `m_pData->GetSkeleton()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L118) **if_statement** `if( !m_pData->GetSkeleton() )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L118) **unary_expression** `!m_pData->GetSkeleton()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L120) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L120) **call_expression** `GetSafeHwnd()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L121) **return_statement** `return;`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L124) **call_expression** `m_pData->GetAniList()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L124) **call_expression** `m_pData->GetAniList().size()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L124) **if_statement** `if( !m_pData->GetAniList().size() )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L124) **unary_expression** `!m_pData->GetAniList().size()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L126) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L126) **call_expression** `GetSafeHwnd()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L127) **return_statement** `return;`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L130) **init_declarator** `szFilter = "<string>"`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L131) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L131) **call_expression** `m_pData->GetFileName()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L131) **init_declarator** `dlg(FALSE,"<string>", m_pData->GetFileName(), OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L132) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinCharDataContainer::GetInstance().GetPath()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L132) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L132) **call_expression** `DxSkinCharDataContainer::GetInstance().GetPath()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L133) **binary_expression** `dlg.DoModal() != IDOK`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L133) **call_expression** `dlg.DoModal()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L133) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L133) **return_statement** `return;`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L135) **call_expression** `CEditorSkinCharView::GetView()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L135) **call_expression** `CEditorSkinCharView::GetView()->CHFSave( dlg.GetFileName().GetString() )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L135) **call_expression** `dlg.GetFileName()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L135) **call_expression** `dlg.GetFileName().GetString()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L135) **init_declarator** `bOK = CEditorSkinCharView::GetView()->CHFSave( dlg.GetFileName().GetString() )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L136) **if_statement** `if ( bOK )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L138) **binary_expression** `m_pSkin && m_pData`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L138) **if_statement** `if ( m_pSkin && m_pData )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L139) **call_expression** `DataShow()`


### CPageCHF::OnBnClickedButtonChfTest — [L143–194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L143-L194)

`void CPageCHF::OnBnClickedButtonChfTest()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L145) **call_expression** `CEditorSkinCharView::GetView()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L145) **call_expression** `CEditorSkinCharView::GetView()->ResetData()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L147) **init_declarator** `szFilter = "<string>"`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L148) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L148) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L149) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinCharDataContainer::GetInstance().GetPath()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L149) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L149) **call_expression** `DxSkinCharDataContainer::GetInstance().GetPath()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L150) **binary_expression** `dlg.DoModal() != IDOK`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L150) **call_expression** `dlg.DoModal()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L150) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L150) **return_statement** `return;`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L152) **call_expression** `dlg.GetFileName()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L152) **init_declarator** `strFileName = dlg.GetFileName()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L155) **call_expression** `dxSkinDummy.LoadFile ( strFileName.c_str() )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L155) **call_expression** `strFileName.c_str()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L155) **init_declarator** `bOK = dxSkinDummy.LoadFile ( strFileName.c_str() )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L156) **if_statement** `if ( !bOK )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L156) **unary_expression** `!bOK`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L158) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L158) **call_expression** `GetSafeHwnd()`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L158) **call_expression** `strFileName.c_str()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L159) **return_statement** `return;`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L162) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_FILENAME, strFileName.c_str() )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L162) **call_expression** `strFileName.c_str()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L163) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_SKELETON, dxSkinDummy.m_strSkeleton.c_str() )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L163) **call_expression** `dxSkinDummy.m_strSkeleton.c_str()`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L164) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_SCALE, dxSkinDummy.m_fScale )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L165) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_HEIGHT, 1.0f )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L166) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_RADIUS, 1.0f )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L167) **call_expression** `SetWin_Check( this, IDC_CHECK_CHF_WORLDOBJECT, FALSE )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L169) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L170) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L172) **call_expression** `m_List_Anim.SetRedraw( FALSE )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L173) **call_expression** `m_List_Piece.SetRedraw( FALSE )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L175) **binary_expression** `i < dxSkinDummy.m_vecANIMINFO.size()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L175) **call_expression** `dxSkinDummy.m_vecANIMINFO.size()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L175) **for_statement** `for ( size_t i = 0; i < dxSkinDummy.m_vecANIMINFO.size(); i++ )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L175) **init_declarator** `i = 0`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L175) **update_expression** `i++`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L178) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L179) **call_expression** `m_List_Anim.InsertItem( i, szTempChar )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L180) **call_expression** `m_List_Anim.SetItemText( i, 1, dxSkinDummy.m_vecANIMINFO[i]->m_szName )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L182) **call_expression** `sprintf( szTempChar, "<string>", dxSkinDummy.m_vecANIMINFO[i]->m_MainType, dxSkinDummy.m_vecANIMINFO[i]->m_SubType )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L183) **call_expression** `m_List_Anim.SetItemText( i, 2, szTempChar )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L186) **binary_expression** `i<PIECE_SIZE`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L186) **for_statement** `for ( int i= 0; i<PIECE_SIZE; ++ i )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L186) **init_declarator** `i= 0`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L186) **update_expression** `++ i`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L188) **call_expression** `m_List_Piece.InsertItem( i, SKINTYPE_STRING::m_szPIECETYPE[i] )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L189) **call_expression** `dxSkinDummy.m_strPIECE[i].c_str()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L189) **call_expression** `m_List_Piece.SetItemText( i, 1, dxSkinDummy.m_strPIECE[i].c_str())`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L192) **call_expression** `m_List_Anim.SetRedraw( TRUE )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L193) **call_expression** `m_List_Piece.SetRedraw( TRUE )`


### CPageCHF::ResetTool — [L196–212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L196-L212)

`void CPageCHF::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L198) **assignment_expression** `m_pSkin = NULL`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L199) **assignment_expression** `m_pData = NULL`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L201) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_FILENAME, "<string>" )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L202) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_SKELETON, "<string>" )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L203) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_SCALE, 1.0f )`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L204) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_HEIGHT, 1.0f )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L205) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_RADIUS, 1.0f )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L206) **call_expression** `SetWin_Check( this, IDC_CHECK_CHF_WORLDOBJECT, FALSE )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L208) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L209) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L211) **call_expression** `SetWin_Text( this, IDC_EDIT_ANI_INSERT_CHF, "<string>" )`


### CPageCHF::DataShow — [L214–227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L214-L227)

`void CPageCHF::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L216) **if_statement** `if ( !m_pData )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L216) **return_statement** `return;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L216) **unary_expression** `!m_pData`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L218) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_FILENAME, m_pData->GetFileName() )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L218) **call_expression** `m_pData->GetFileName()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L219) **call_expression** `SetWin_Text( this, IDC_EDIT_CHF_SKELETON, m_pData->GetSkeletonName() )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L219) **call_expression** `m_pData->GetSkeletonName()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L220) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_SCALE, m_pData->m_fScale )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L221) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_HEIGHT, m_pData->m_fHeight )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L222) **call_expression** `SetWin_Num_float( this, IDC_EDIT_CHF_RADIUS, m_pData->m_fRadius )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L223) **call_expression** `SetWin_Check( this, IDC_CHECK_CHF_WORLDOBJECT, m_pData->m_bWorldObj )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L225) **call_expression** `DataShowAnim()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L226) **call_expression** `DataShowPiece()`


### CPageCHF::DataShowAnim — [L229–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L229-L250)

`void CPageCHF::DataShowAnim()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L231) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L233) **if_statement** `if ( !m_pData )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L233) **return_statement** `return;`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L233) **unary_expression** `!m_pData`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L235) **call_expression** `m_List_Anim.SetRedraw( FALSE )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L237) **call_expression** `m_pData->GetAniList ()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L237) **init_declarator** `vecAnim = m_pData->GetAniList ()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **binary_expression** `i<(int)vecAnim.size()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **call_expression** `vecAnim.size()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **cast_expression** `(int)vecAnim.size()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **for_statement** `for ( int i= 0; i<(int)vecAnim.size(); ++ i )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **init_declarator** `i= 0`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L238) **update_expression** `++ i`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L241) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L242) **call_expression** `m_List_Anim.InsertItem( i, szTempChar )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L243) **call_expression** `m_List_Anim.SetItemText( i, 1, vecAnim[i]->pAnimCont->m_szName )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L245) **call_expression** `sprintf( szTempChar, "<string>", vecAnim[i]->pAnimCont->m_MainType, vecAnim[i]->pAnimCont->m_SubType )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L246) **call_expression** `m_List_Anim.SetItemText( i, 2, szTempChar )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L249) **call_expression** `m_List_Anim.SetRedraw( TRUE )`


### CPageCHF::DataShowPiece — [L252–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L252-L275)

`void CPageCHF::DataShowPiece()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L254) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L256) **if_statement** `if ( !m_pData )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L256) **return_statement** `return;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L256) **unary_expression** `!m_pData`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L258) **call_expression** `m_List_Piece.SetRedraw( FALSE )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L260) **binary_expression** `i<PIECE_SIZE`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L260) **for_statement** `for ( int i= 0; i<PIECE_SIZE; ++ i )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L260) **init_declarator** `i= 0`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L260) **update_expression** `++ i`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L262) **call_expression** `m_List_Piece.InsertItem( i, SKINTYPE_STRING::m_szPIECETYPE[i] )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L264) **call_expression** `m_pData->GetAttBone(i)`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L264) **if_statement** `if ( m_pData->GetAttBone(i) )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L266) **call_expression** `m_List_Piece.SetItemText( i, 1, m_pData->GetAttBone(i)->GetFileName() )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L266) **call_expression** `m_pData->GetAttBone(i)`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L266) **call_expression** `m_pData->GetAttBone(i)->GetFileName()`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L268) **call_expression** `m_pData->GetPiece(i)`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L268) **if_statement** `if ( m_pData->GetPiece(i) )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L270) **call_expression** `m_List_Piece.SetItemText( i, 1, m_pData->GetPiece(i)->m_szFileName )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L270) **call_expression** `m_pData->GetPiece(i)`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L274) **call_expression** `m_List_Piece.SetRedraw( TRUE )`


### CPageCHF::ResetAnimation — [L277–290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L277-L290)

`void CPageCHF::ResetAnimation()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L279) **if_statement** `if ( !m_pSkin )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L279) **return_statement** `return;`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L279) **unary_expression** `!m_pSkin`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L280) **if_statement** `if ( !m_pData )`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L280) **return_statement** `return;`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L280) **unary_expression** `!m_pData`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L282) **call_expression** `m_pSkin->ResetAnimationCore()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L283) **call_expression** `m_pData->ResetAnimationCore()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L285) **binary_expression** `m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L285) **call_expression** `m_pSkin->GetSkeleton()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L285) **if_statement** `if ( m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L286) **call_expression** `m_pSkin->GetSkeleton()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L286) **call_expression** `m_pSkin->GetSkeleton()->pBoneRoot->ResetBone()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L288) **binary_expression** `m_pData->GetSkeleton() && m_pData->GetSkeleton()->pBoneRoot`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L288) **call_expression** `m_pData->GetSkeleton()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L288) **if_statement** `if ( m_pData->GetSkeleton() && m_pData->GetSkeleton()->pBoneRoot )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L289) **call_expression** `m_pData->GetSkeleton()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L289) **call_expression** `m_pData->GetSkeleton()->pBoneRoot->ResetBone()`


### CPageCHF::OnBnClickedButtonChfPieceCps — [L292–357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L292-L357)

`void CPageCHF::OnBnClickedButtonChfPieceCps()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L294) **if_statement** `if ( !m_pSkin )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L294) **return_statement** `return;`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L294) **unary_expression** `!m_pSkin`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L295) **if_statement** `if ( !m_pData )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L295) **return_statement** `return;`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L295) **unary_expression** `!m_pData`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L297) **init_declarator** `szFilterInput = "<string>"`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L298) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L298) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L299) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxSkinPieceContainer::GetInstance().GetPath()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L299) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L299) **call_expression** `DxSkinPieceContainer::GetInstance().GetPath()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L300) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L300) **call_expression** `dlgInput.DoModal()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L300) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L300) **return_statement** `return;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L302) **call_expression** `dlgInput.GetFileName()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L302) **init_declarator** `strFILE = dlgInput.GetFileName()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L303) **init_declarator** `pPiece = new DxSkinPiece`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L303) **new_expression** `new DxSkinPiece`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L304) **call_expression** `CEditorSkinCharView::GetView()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L304) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L304) **call_expression** `pPiece->LoadPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L304) **call_expression** `strFILE.c_str()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L304) **init_declarator** `hr = pPiece->LoadPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L305) **call_expression** `FAILED(hr)`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L305) **if_statement** `if ( FAILED(hr) )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L307) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L307) **call_expression** `GetSafeHwnd()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L307) **call_expression** `strFILE.c_str()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L308) **call_expression** `SAFE_DELETE( pPiece )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L309) **return_statement** `return;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L313) **call_expression** `m_pData->GetSkeletonName()`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L313) **init_declarator** `strFile1( m_pData->GetSkeletonName() )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L314) **call_expression** `strFile1.MakeLower()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L316) **init_declarator** `strFile2( pPiece->m_szSkeleton )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L317) **call_expression** `strFile2.MakeLower()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L319) **binary_expression** `_tcscmp(strFile1.GetString(),strFile2.GetString()) != 0`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L319) **call_expression** `_tcscmp(strFile1.GetString(),strFile2.GetString())`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L319) **call_expression** `strFile1.GetString()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L319) **call_expression** `strFile2.GetString()`
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L319) **if_statement** `if( _tcscmp(strFile1.GetString(),strFile2.GetString()) != 0 )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L321) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L321) **call_expression** `GetSafeHwnd()`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L321) **call_expression** `strFILE.c_str()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L322) **call_expression** `SAFE_DELETE( pPiece )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L323) **return_statement** `return;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L326) **call_expression** `m_pSkin->ResetPiece( pPiece->m_emType )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L327) **call_expression** `CEditorSkinCharView::GetView()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L327) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L327) **call_expression** `m_pData->ResetPiece( CEditorSkinCharView::GetView()->Get3DDevice(), pPiece->m_emType )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L329) **call_expression** `SAFE_DELETE( pPiece )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L330) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L330) **call_expression** `DxSkinPieceContainer::GetInstance().DeletePiece ( strFILE.c_str() )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L330) **call_expression** `strFILE.c_str()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L332) **assignment_expression** `hr = m_pData->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L332) **call_expression** `CEditorSkinCharView::GetView()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L332) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L332) **call_expression** `m_pData->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L332) **call_expression** `strFILE.c_str()`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L333) **call_expression** `FAILED(hr)`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L333) **if_statement** `if ( FAILED(hr) )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L335) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L335) **call_expression** `GetSafeHwnd()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L335) **call_expression** `strFILE.c_str()`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L336) **return_statement** `return;`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L339) **assignment_expression** `hr = m_pSkin->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L339) **call_expression** `CEditorSkinCharView::GetView()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L339) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L339) **call_expression** `m_pSkin->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L339) **call_expression** `strFILE.c_str()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L340) **call_expression** `FAILED(hr)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L340) **if_statement** `if ( FAILED(hr) )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L342) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L342) **call_expression** `GetSafeHwnd()`
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L342) **call_expression** `strFILE.c_str()`
- [L343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L343) **return_statement** `return;`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L346) **call_expression** `DataShowPiece()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L348) **binary_expression** `nItem < m_List_Piece.GetItemCount()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L348) **call_expression** `m_List_Piece.GetItemCount()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L348) **for_statement** `for( int nItem = 0; nItem < m_List_Piece.GetItemCount(); nItem++)`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L348) **init_declarator** `nItem = 0`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L348) **update_expression** `nItem++`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L350) **call_expression** `m_List_Piece.GetItemText( nItem, 1 )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L350) **init_declarator** `str = m_List_Piece.GetItemText( nItem, 1 )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L351) **binary_expression** `_tcscmp( strFILE.c_str(), str.c_str() ) == 0`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L351) **call_expression** `_tcscmp( strFILE.c_str(), str.c_str() )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L351) **call_expression** `str.c_str()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L351) **call_expression** `strFILE.c_str()`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L351) **if_statement** `if( _tcscmp( strFILE.c_str(), str.c_str() ) == 0 )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L353) **call_expression** `m_List_Piece.EnsureVisible( nItem, TRUE )`
- [L354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L354) **call_expression** `m_List_Piece.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageCHF::OnBnClickedButtonChfPieceReset — [L359–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L359-L371)

`void CPageCHF::OnBnClickedButtonChfPieceReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L361) **if_statement** `if ( !m_pSkin )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L361) **return_statement** `return;`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L361) **unary_expression** `!m_pSkin`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L362) **if_statement** `if ( !m_pData )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L362) **return_statement** `return;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L362) **unary_expression** `!m_pData`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L364) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L364) **call_expression** `m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L364) **init_declarator** `nSelect = m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L365) **binary_expression** `nSelect == -1`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L365) **if_statement** `if( nSelect == -1 )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L365) **return_statement** `return;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L367) **call_expression** `m_pSkin->ResetPiece( nSelect )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L368) **call_expression** `CEditorSkinCharView::GetView()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L368) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L368) **call_expression** `m_pData->ResetPiece( CEditorSkinCharView::GetView()->Get3DDevice(), nSelect )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L370) **call_expression** `DataShowPiece()`


### CPageCHF::OnBnClickedButtonChfAnimPlay — [L373–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L373-L383)

`void CPageCHF::OnBnClickedButtonChfAnimPlay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L375) **if_statement** `if ( !m_pSkin )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L375) **return_statement** `return;`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L375) **unary_expression** `!m_pSkin`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L376) **if_statement** `if ( !m_pData )`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L376) **return_statement** `return;`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L376) **unary_expression** `!m_pData`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L378) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L378) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L378) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L379) **binary_expression** `nSelect == -1`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L379) **if_statement** `if( nSelect == -1 )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L379) **return_statement** `return;`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L380) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L380) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L381) **call_expression** `m_pSkin->SELECTANI( str.c_str() )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L381) **call_expression** `str.c_str()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L382) **call_expression** `m_pData->SELECTANI( str.c_str() )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L382) **call_expression** `str.c_str()`


### CPageCHF::OnBnClickedButtonChfAnimStop — [L385–391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L385-L391)

`void CPageCHF::OnBnClickedButtonChfAnimStop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L387) **if_statement** `if ( !m_pSkin )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L387) **return_statement** `return;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L387) **unary_expression** `!m_pSkin`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L388) **if_statement** `if ( !m_pData )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L388) **return_statement** `return;`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L388) **unary_expression** `!m_pData`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L390) **call_expression** `ResetAnimation()`


### CPageCHF::OnBnClickedButtonChfAnimAddcfg — [L393–447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L393-L447)

`void CPageCHF::OnBnClickedButtonChfAnimAddcfg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L395) **if_statement** `if ( !m_pSkin )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L395) **return_statement** `return;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L395) **unary_expression** `!m_pSkin`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L396) **if_statement** `if ( !m_pData )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L396) **return_statement** `return;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L396) **unary_expression** `!m_pData`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L398) **call_expression** `m_pData->GetSkeleton()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L398) **if_statement** `if ( !m_pData->GetSkeleton() )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L398) **unary_expression** `!m_pData->GetSkeleton()`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L400) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L400) **call_expression** `GetSafeHwnd()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L401) **return_statement** `return;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L404) **init_declarator** `szFilterInput = "<string>"`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L405) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L405) **init_declarator** `dlg( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput, this )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L406) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinAniMan::GetInstance().GetPath()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L406) **call_expression** `DxSkinAniMan::GetInstance()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L406) **call_expression** `DxSkinAniMan::GetInstance().GetPath()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L407) **binary_expression** `dlg.DoModal() != IDOK`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L407) **call_expression** `dlg.DoModal()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L407) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L407) **return_statement** `return;`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L409) **call_expression** `dlg.GetFileName()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L409) **call_expression** `dlg.GetFileName().GetString()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L409) **init_declarator** `strFile = dlg.GetFileName().GetString()`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L410) **call_expression** `strFile.ReverseFind ( "<string>" )`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L410) **init_declarator** `nIndex = strFile.ReverseFind ( "<string>" )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L411) **binary_expression** `strFile.Left(nIndex) + "<string>"`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L411) **call_expression** `strFile.Left(nIndex)`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L411) **init_declarator** `strFileName = strFile.Left(nIndex) + "<string>"`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `CEditorSkinCharView::GetView()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `DxSkinAniMan::GetInstance()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `m_pData->GetSkeletonName()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **call_expression** `strFileName.c_str()`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L413) **init_declarator** `pAnim = DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L414) **if_statement** `if ( !pAnim )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L414) **unary_expression** `!pAnim`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L416) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L416) **call_expression** `GetSafeHwnd()`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L416) **call_expression** `strFileName.c_str()`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L417) **return_statement** `return;`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L420) **call_expression** `ResetAnimation()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L422) **call_expression** `CEditorSkinCharView::GetView()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L422) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L422) **call_expression** `m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L422) **call_expression** `strFileName.c_str()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L422) **init_declarator** `bOK = m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L423) **if_statement** `if ( !bOK )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L423) **unary_expression** `!bOK`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L425) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L425) **call_expression** `GetSafeHwnd()`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L425) **call_expression** `strFileName.c_str()`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L426) **return_statement** `return;`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L429) **assignment_expression** `bOK = m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L429) **call_expression** `CEditorSkinCharView::GetView()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L429) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L429) **call_expression** `m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L429) **call_expression** `strFileName.c_str()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L430) **if_statement** `if ( !bOK )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L430) **unary_expression** `!bOK`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L432) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L432) **call_expression** `GetSafeHwnd()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L432) **call_expression** `strFileName.c_str()`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L433) **return_statement** `return;`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L436) **call_expression** `DataShowAnim()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L438) **binary_expression** `nItem < m_List_Anim.GetItemCount()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L438) **call_expression** `m_List_Anim.GetItemCount()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L438) **for_statement** `for( int nItem = 0; nItem < m_List_Anim.GetItemCount(); nItem++)`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L438) **init_declarator** `nItem = 0`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L438) **update_expression** `nItem++`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L440) **call_expression** `m_List_Anim.GetItemText( nItem, 1 )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L440) **init_declarator** `str = m_List_Anim.GetItemText( nItem, 1 )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L441) **binary_expression** `_tcscmp( strFileName.c_str(), str.c_str() ) == 0`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L441) **call_expression** `_tcscmp( strFileName.c_str(), str.c_str() )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L441) **call_expression** `str.c_str()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L441) **call_expression** `strFileName.c_str()`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L441) **if_statement** `if( _tcscmp( strFileName.c_str(), str.c_str() ) == 0 )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L443) **call_expression** `m_List_Anim.EnsureVisible( nItem, TRUE )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L444) **call_expression** `m_List_Anim.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageCHF::OnBnClickedButtonChfAnimDelete — [L449–468](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L449-L468)

`void CPageCHF::OnBnClickedButtonChfAnimDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L451) **if_statement** `if ( !m_pSkin )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L451) **return_statement** `return;`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L451) **unary_expression** `!m_pSkin`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L452) **if_statement** `if ( !m_pData )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L452) **return_statement** `return;`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L452) **unary_expression** `!m_pData`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L454) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L454) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L454) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L455) **binary_expression** `nSelect == -1`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L455) **if_statement** `if( nSelect == -1 )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L455) **return_statement** `return;`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L456) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L456) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L458) **call_expression** `ResetAnimation()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L460) **call_expression** `m_pSkin->ReleaseAnimation( str.c_str() )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L460) **call_expression** `str.c_str()`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L461) **call_expression** `m_pData->ReleaseAnimation( str.c_str() )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L461) **call_expression** `str.c_str()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L463) **call_expression** `DataShowAnim()`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L465) **binary_expression** `nSelect > 1`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L465) **binary_expression** `nSelect-1`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L465) **conditional_expression** `nSelect > 1? nSelect-1:nSelect`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L465) **init_declarator** `nNewSelect = nSelect > 1? nSelect-1:nSelect`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L466) **call_expression** `m_List_Anim.EnsureVisible( nNewSelect, TRUE )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L467) **call_expression** `m_List_Anim.SetItemState( nNewSelect, LVIS_SELECTED, LVIS_SELECTED )`


### CPageCHF::OnBnClickedButtonChfAnimClear — [L470–495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L470-L495)

`void CPageCHF::OnBnClickedButtonChfAnimClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L472) **if_statement** `if ( !m_pSkin )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L472) **return_statement** `return;`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L472) **unary_expression** `!m_pSkin`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L473) **if_statement** `if ( !m_pData )`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L473) **return_statement** `return;`
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L473) **unary_expression** `!m_pData`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L475) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L475) **call_expression** `GetSafeHwnd()`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L475) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L476) **binary_expression** `nRETURN != IDYES`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L476) **if_statement** `if ( nRETURN != IDYES )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L476) **return_statement** `return;`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L478) **call_expression** `ResetAnimation()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L480) **call_expression** `m_pSkin->GetAniList()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L480) **init_declarator** `vecNode = m_pSkin->GetAniList()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L481) **binary_expression** `i<vecNode.size()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L481) **call_expression** `vecNode.size()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L481) **for_statement** `for( size_t i=0; i<vecNode.size(); ++i )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L481) **init_declarator** `i=0`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L481) **update_expression** `++i`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L483) **init_declarator** `strAniName = vecNode[i]->pAnimCont->m_szName`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L484) **call_expression** `m_pSkin->ReleaseAnimation( strAniName.c_str() )`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L484) **call_expression** `strAniName.c_str()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L487) **assignment_expression** `vecNode = m_pData->GetAniList()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L487) **call_expression** `m_pData->GetAniList()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L488) **binary_expression** `i<vecNode.size()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L488) **call_expression** `vecNode.size()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L488) **for_statement** `for( size_t i=0; i<vecNode.size(); ++i )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L488) **init_declarator** `i=0`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L488) **update_expression** `++i`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L490) **init_declarator** `strAniName = vecNode[i]->pAnimCont->m_szName`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L491) **call_expression** `m_pData->ReleaseAnimation( strAniName.c_str() )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L491) **call_expression** `strAniName.c_str()`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L494) **call_expression** `DataShowAnim()`


### CPageCHF::OnBnClickedButtonChfSkeleton — [L497–535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L497-L535)

`void CPageCHF::OnBnClickedButtonChfSkeleton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L499) **if_statement** `if ( !m_pSkin )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L499) **return_statement** `return;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L499) **unary_expression** `!m_pSkin`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L500) **if_statement** `if ( !m_pData )`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L500) **return_statement** `return;`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L500) **unary_expression** `!m_pData`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L502) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L502) **call_expression** `GetSafeHwnd()`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L502) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L503) **binary_expression** `nRETURN != IDYES`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L503) **if_statement** `if ( nRETURN != IDYES )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L503) **return_statement** `return;`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L505) **init_declarator** `szFilterInput = "<string>"`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L506) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L506) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput, this )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L507) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxBoneCollector::GetInstance().GetPath()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L507) **call_expression** `DxBoneCollector::GetInstance()`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L507) **call_expression** `DxBoneCollector::GetInstance().GetPath()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L508) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L508) **call_expression** `dlgInput.DoModal()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L508) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L508) **return_statement** `return;`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L510) **call_expression** `dlgInput.GetFileName()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L510) **init_declarator** `strSkeleton = dlgInput.GetFileName()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **call_expression** `CEditorSkinCharView::GetView()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **call_expression** `DxBoneCollector::GetInstance()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **call_expression** `DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **call_expression** `strSkeleton.c_str()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L511) **init_declarator** `* pSkeleton = DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L512) **if_statement** `if ( pSkeleton )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L514) **call_expression** `ResetAnimation()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L516) **call_expression** `m_pData->ClearAll()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L517) **call_expression** `m_pSkin->ClearAll()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L519) **call_expression** `CEditorSkinCharView::GetView()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L519) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L519) **call_expression** `m_pData->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L519) **call_expression** `strSkeleton.c_str()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L519) **init_declarator** `bOK = m_pData->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L520) **if_statement** `if ( !bOK )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L520) **unary_expression** `!bOK`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L522) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strSkeleton.c_str() )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L522) **call_expression** `GetSafeHwnd()`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L522) **call_expression** `strSkeleton.c_str()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L523) **return_statement** `return;`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L526) **assignment_expression** `bOK = m_pSkin->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L526) **call_expression** `CEditorSkinCharView::GetView()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L526) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L526) **call_expression** `m_pSkin->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L526) **call_expression** `strSkeleton.c_str()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L527) **if_statement** `if ( !bOK )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L527) **unary_expression** `!bOK`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L529) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strSkeleton.c_str() )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L529) **call_expression** `GetSafeHwnd()`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L529) **call_expression** `strSkeleton.c_str()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L530) **return_statement** `return;`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L533) **call_expression** `DataShow()`


### CPageCHF::OnBnClickedButtonChfApply — [L537–551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L537-L551)

`void CPageCHF::OnBnClickedButtonChfApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L539) **if_statement** `if ( !m_pSkin )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L539) **return_statement** `return;`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L539) **unary_expression** `!m_pSkin`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L540) **if_statement** `if ( !m_pData )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L540) **return_statement** `return;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L540) **unary_expression** `!m_pData`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L542) **assignment_expression** `m_pData->m_fScale = GetWin_Num_float( this, IDC_EDIT_CHF_SCALE )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L542) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CHF_SCALE )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L543) **assignment_expression** `m_pData->m_fHeight = GetWin_Num_float( this, IDC_EDIT_CHF_HEIGHT )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L543) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CHF_HEIGHT )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L544) **assignment_expression** `m_pData->m_fRadius = GetWin_Num_float( this, IDC_EDIT_CHF_RADIUS )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L544) **call_expression** `GetWin_Num_float( this, IDC_EDIT_CHF_RADIUS )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L545) **assignment_expression** `m_pData->m_bWorldObj = GetWin_Check( this, IDC_CHECK_CHF_WORLDOBJECT )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L545) **call_expression** `GetWin_Check( this, IDC_CHECK_CHF_WORLDOBJECT )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L546) **call_expression** `m_pData->SetRadiusHeight()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L548) **call_expression** `m_pSkin->SetScale( m_pData->m_fScale )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L549) **call_expression** `m_pSkin->SetRadiusHeight( m_pData )`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L550) **call_expression** `m_pSkin->SetWorldObj( m_pData->m_bWorldObj )`


### CPageCHF::OnNMDblclkListChfAnim — [L554–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L554-L568)

`void CPageCHF::OnNMDblclkListChfAnim(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L556) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L556) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L558) **assignment_expression** `*pResult = 0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L560) **if_statement** `if ( !m_pSkin )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L560) **return_statement** `return;`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L560) **unary_expression** `!m_pSkin`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L561) **if_statement** `if ( !m_pData )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L561) **return_statement** `return;`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L561) **unary_expression** `!m_pData`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L563) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L563) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L563) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L564) **binary_expression** `nSelect == -1`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L564) **if_statement** `if( nSelect == -1 )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L564) **return_statement** `return;`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L565) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L565) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L566) **call_expression** `m_pSkin->SELECTANI( str.c_str() )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L566) **call_expression** `str.c_str()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L567) **call_expression** `m_pData->SELECTANI( str.c_str() )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L567) **call_expression** `str.c_str()`


### CPageCHF::OnBnClickedButtonChfPieceAbl — [L571–604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L571-L604)

`void CPageCHF::OnBnClickedButtonChfPieceAbl()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L573) **if_statement** `if ( !m_pSkin )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L573) **return_statement** `return;`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L573) **unary_expression** `!m_pSkin`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L574) **if_statement** `if ( !m_pData )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L574) **return_statement** `return;`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L574) **unary_expression** `!m_pData`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L576) **init_declarator** `szFilterInput = "<string>"`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L577) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L577) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L578) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L578) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L578) **call_expression** `DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L579) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L579) **call_expression** `dlgInput.DoModal()`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L579) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L579) **return_statement** `return;`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L581) **call_expression** `dlgInput.GetFileName()`
- [L581](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L581) **init_declarator** `strFILE = dlgInput.GetFileName()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **call_expression** `CEditorSkinCharView::GetView()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **call_expression** `DxAttBoneLinkContainer::GetInstance().LoadData( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **call_expression** `strFILE.c_str()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L583) **init_declarator** `* pBoneLink = DxAttBoneLinkContainer::GetInstance().LoadData( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L584) **if_statement** `if ( !pBoneLink )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L584) **unary_expression** `!pBoneLink`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L586) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L586) **call_expression** `GetSafeHwnd()`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L586) **call_expression** `strFILE.c_str()`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L587) **return_statement** `return;`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L590) **call_expression** `CEditorSkinCharView::GetView()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L590) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L590) **call_expression** `m_pSkin->SetAttBone( pBoneLink, CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L591) **call_expression** `CEditorSkinCharView::GetView()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L591) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L591) **call_expression** `m_pData->SetAttBone( pBoneLink, CEditorSkinCharView::GetView()->Get3DDevice(), TRUE, 0 )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L593) **call_expression** `DataShowPiece()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L595) **binary_expression** `nItem < m_List_Piece.GetItemCount()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L595) **call_expression** `m_List_Piece.GetItemCount()`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L595) **for_statement** `for( int nItem = 0; nItem < m_List_Piece.GetItemCount(); nItem++)`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L595) **init_declarator** `nItem = 0`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L595) **update_expression** `nItem++`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L597) **call_expression** `m_List_Piece.GetItemText( nItem, 1 )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L597) **init_declarator** `str = m_List_Piece.GetItemText( nItem, 1 )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L598) **binary_expression** `_tcscmp( strFILE.c_str(), str.c_str() ) == 0`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L598) **call_expression** `_tcscmp( strFILE.c_str(), str.c_str() )`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L598) **call_expression** `str.c_str()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L598) **call_expression** `strFILE.c_str()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L598) **if_statement** `if( _tcscmp( strFILE.c_str(), str.c_str() ) == 0 )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L600) **call_expression** `m_List_Piece.EnsureVisible( nItem, TRUE )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L601) **call_expression** `m_List_Piece.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageCHF::OnBnClickedButtonAniInsertChf — [L606–651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L606-L651)

`void CPageCHF::OnBnClickedButtonAniInsertChf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L608) **if_statement** `if ( !m_pData )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L608) **return_statement** `return;`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L608) **unary_expression** `!m_pData`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L609) **if_statement** `if ( !m_pSkin )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L609) **return_statement** `return;`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L609) **unary_expression** `!m_pSkin`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L611) **call_expression** `GetWin_Text( this, IDC_EDIT_ANI_INSERT_CHF )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L611) **init_declarator** `strAni = GetWin_Text( this, IDC_EDIT_ANI_INSERT_CHF )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L612) **binary_expression** `strAni.GetLength() <= 0`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L612) **call_expression** `strAni.GetLength()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L612) **if_statement** `if ( strAni.GetLength() <= 0 )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L612) **return_statement** `return;`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L614) **call_expression** `strAni.ReverseFind ( "<string>" )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L614) **init_declarator** `nIndex = strAni.ReverseFind ( "<string>" )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L615) **binary_expression** `strAni.Left(nIndex) + "<string>"`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L615) **call_expression** `strAni.Left(nIndex)`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L615) **init_declarator** `strFileName = strAni.Left(nIndex) + "<string>"`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `CEditorSkinCharView::GetView()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `DxSkinAniMan::GetInstance()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `m_pData->GetSkeletonName()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **call_expression** `strFileName.c_str()`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L617) **init_declarator** `pAnim = DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L618) **if_statement** `if ( !pAnim )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L618) **unary_expression** `!pAnim`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L620) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L620) **call_expression** `GetSafeHwnd()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L620) **call_expression** `strFileName.c_str()`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L621) **return_statement** `return;`
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L624) **call_expression** `ResetAnimation()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L626) **call_expression** `CEditorSkinCharView::GetView()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L626) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L626) **call_expression** `m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L626) **call_expression** `strFileName.c_str()`
- [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L626) **init_declarator** `bOK = m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L627) **if_statement** `if ( !bOK )`
- [L627](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L627) **unary_expression** `!bOK`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L629) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L629) **call_expression** `GetSafeHwnd()`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L629) **call_expression** `strFileName.c_str()`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L630) **return_statement** `return;`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L633) **assignment_expression** `bOK = m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L633) **call_expression** `CEditorSkinCharView::GetView()`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L633) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L633) **call_expression** `m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L633) **call_expression** `strFileName.c_str()`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L634) **if_statement** `if ( !bOK )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L634) **unary_expression** `!bOK`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L636) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L636) **call_expression** `GetSafeHwnd()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L636) **call_expression** `strFileName.c_str()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L637) **return_statement** `return;`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L640) **call_expression** `DataShowAnim()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L642) **binary_expression** `nItem < m_List_Anim.GetItemCount()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L642) **call_expression** `m_List_Anim.GetItemCount()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L642) **for_statement** `for( int nItem = 0; nItem < m_List_Anim.GetItemCount(); nItem++)`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L642) **init_declarator** `nItem = 0`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L642) **update_expression** `nItem++`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L644) **call_expression** `m_List_Anim.GetItemText( nItem, 1 )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L644) **init_declarator** `str = m_List_Anim.GetItemText( nItem, 1 )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L645) **binary_expression** `_tcscmp( strFileName.c_str(), str.c_str() ) == 0`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L645) **call_expression** `_tcscmp( strFileName.c_str(), str.c_str() )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L645) **call_expression** `str.c_str()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L645) **call_expression** `strFileName.c_str()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L645) **if_statement** `if( _tcscmp( strFileName.c_str(), str.c_str() ) == 0 )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L647) **call_expression** `m_List_Anim.EnsureVisible( nItem, TRUE )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L648) **call_expression** `m_List_Anim.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageCHF::OnBnClickedButtonChfPieceVcf — [L654–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L654-L687)

`void CPageCHF::OnBnClickedButtonChfPieceVcf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L656) **if_statement** `if ( !m_pSkin )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L656) **return_statement** `return;`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L656) **unary_expression** `!m_pSkin`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L657) **if_statement** `if ( !m_pData )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L657) **return_statement** `return;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L657) **unary_expression** `!m_pData`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L659) **init_declarator** `szFilterInput = "<string>"`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L660) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L660) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L661) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxVehicleDataContainer::GetInstance().GetPath()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L661) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L661) **call_expression** `DxVehicleDataContainer::GetInstance().GetPath()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L662) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L662) **call_expression** `dlgInput.DoModal()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L662) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L662) **return_statement** `return;`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L664) **call_expression** `dlgInput.GetFileName()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L664) **init_declarator** `strFILE = dlgInput.GetFileName()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **call_expression** `CEditorSkinCharView::GetView()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **call_expression** `DxVehicleDataContainer::GetInstance().LoadData( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **call_expression** `strFILE.c_str()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L666) **init_declarator** `* pVehicleData = DxVehicleDataContainer::GetInstance().LoadData( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L667) **if_statement** `if ( !pVehicleData )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L667) **unary_expression** `!pVehicleData`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L669) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L669) **call_expression** `GetSafeHwnd()`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L669) **call_expression** `strFILE.c_str()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L670) **return_statement** `return;`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L673) **call_expression** `CEditorSkinCharView::GetView()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L673) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L673) **call_expression** `m_pSkin->SetVehicle( pVehicleData, CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L674) **call_expression** `CEditorSkinCharView::GetView()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L674) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L674) **call_expression** `m_pData->SetVehicle( pVehicleData, CEditorSkinCharView::GetView()->Get3DDevice(), TRUE, 0 )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L676) **call_expression** `DataShowPiece()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L678) **binary_expression** `nItem < m_List_Piece.GetItemCount()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L678) **call_expression** `m_List_Piece.GetItemCount()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L678) **for_statement** `for( int nItem = 0; nItem < m_List_Piece.GetItemCount(); nItem++)`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L678) **init_declarator** `nItem = 0`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L678) **update_expression** `nItem++`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L680) **call_expression** `m_List_Piece.GetItemText( nItem, 1 )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L680) **init_declarator** `str = m_List_Piece.GetItemText( nItem, 1 )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L681) **binary_expression** `_tcscmp( strFILE.c_str(), str.c_str() ) == 0`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L681) **call_expression** `_tcscmp( strFILE.c_str(), str.c_str() )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L681) **call_expression** `str.c_str()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L681) **call_expression** `strFILE.c_str()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L681) **if_statement** `if( _tcscmp( strFILE.c_str(), str.c_str() ) == 0 )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L683) **call_expression** `m_List_Piece.EnsureVisible( nItem, TRUE )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L684) **call_expression** `m_List_Piece.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


## Global, member initializer and inline expression evidence
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L14) **call_expression** `IMPLEMENT_DYNAMIC(CPageCHF, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CPageCHF, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_NEW, OnBnClickedButtonChfNew)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_LOAD, OnBnClickedButtonChfLoad)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageCHF.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CHF_SAVE, OnBnClickedButtonChfSave)`
