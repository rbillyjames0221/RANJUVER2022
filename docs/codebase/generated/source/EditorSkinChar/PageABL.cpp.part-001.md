# RanSource/EditorSkinChar/PageABL.cpp — part 1

[Back to file index](PageABL.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L5) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L6) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L7) `PageABL.h` — relative-exact: [RanSource/EditorSkinChar/PageABL.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinChar/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L10) `DxEffectMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/DxEffectMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/DxEffectMan.h)


## Types, fields, declarations, enumerators and macros
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L12) **declaration** `extern std::string g_strPICK_BONE;`


## Function list
- [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L18-L27) `CPageABL::CPageABL(LOGFONT logfont) : CPropertyPage(CPageABL::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )` → [`CPageABL`](../../symbols/b6.md#sym-b6c84cdb8fda990475fa7618de94753204683501)
- [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L29-L32) `CPageABL::~CPageABL()` → [`~CPageABL`](../../symbols/57.md#sym-575dfcc7a0d5a90b36b956c7c829ecec5ebf725a)
- [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L34-L37) `void CPageABL::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L70–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L70-L96) `BOOL CPageABL::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L98–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L98-L161) `void CPageABL::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L163–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L163-L172) `void CPageABL::OnBnClickedButtonAblNew()` → [`OnBnClickedButtonAblNew`](../../symbols/1e.md#sym-1e50edc452d8d207a09a8bc125ba5c98f39dca89)
- [L174–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L174-L190) `void CPageABL::OnBnClickedButtonAblLoad()` → [`OnBnClickedButtonAblLoad`](../../symbols/1a.md#sym-1a82eece88c29922b21f6eb89909ba1734f4df0f)
- [L192–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L192-L236) `void CPageABL::OnBnClickedButtonAblSave()` → [`OnBnClickedButtonAblSave`](../../symbols/6a.md#sym-6ac1d2fc752a4b14809c05df496737fcc66b747d)
- [L238–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L238-L259) `void CPageABL::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L261–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L261-L291) `void CPageABL::OnBnClickedAblButtonSkeleton()` → [`OnBnClickedAblButtonSkeleton`](../../symbols/9a.md#sym-9acfb17e32586fb9c26231b264472442fb4163c8)
- [L293–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L293-L317) `void CPageABL::OnBnClickedAblButtonBonedata()` → [`OnBnClickedAblButtonBonedata`](../../symbols/85.md#sym-8512091e5b227eb57b998cef8ad21e4c9df776b1)
- [L319–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L319-L340) `void CPageABL::OnBnClickedAblButtonMaskp()` → [`OnBnClickedAblButtonMaskp`](../../symbols/d4.md#sym-d42b87b8822df7bd1df951bfc6761df45b37ed53)
- [L342–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L342-L356) `void CPageABL::OnBnClickedAblButtonBonelink()` → [`OnBnClickedAblButtonBonelink`](../../symbols/e5.md#sym-e5fdb4988edf6172fcdc1688fc0086a4099fca21)
- [L358–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L358-L374) `void CPageABL::OnBnClickedAblButtonEditmat1()` → [`OnBnClickedAblButtonEditmat1`](../../symbols/d0.md#sym-d0b49dc289d4441866c04e48739f8c3dca0368dc)
- [L376–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L376-L392) `void CPageABL::OnBnClickedAblButtonEditmat2()` → [`OnBnClickedAblButtonEditmat2`](../../symbols/ce.md#sym-ce1c38f03e9176d952faae0968948a8411f40eb9)
- [L394–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L394-L400) `void CPageABL::OnBnClickedAblButtonResetMat01()` → [`OnBnClickedAblButtonResetMat01`](../../symbols/98.md#sym-9866bb98f00b3c33bcc7b1f7ef336740a4fb2c29)
- [L402–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L402-L408) `void CPageABL::OnBnClickedAblButtonResetMat02()` → [`OnBnClickedAblButtonResetMat02`](../../symbols/b9.md#sym-b931ba656535a7b255ce9513e189524b3f90f17a)
- [L410–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L410-L421) `void CPageABL::OnBnClickedAblButtonMaskpReset()` → [`OnBnClickedAblButtonMaskpReset`](../../symbols/51.md#sym-518588632181f90c9a163b54b7621883675a2d94)
- [L423–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L423-L433) `void CPageABL::OnCbnSelchangeAblComboStrike()` → [`OnCbnSelchangeAblComboStrike`](../../symbols/46.md#sym-46c7f28a75bddc9ebd9c91768582b63f2643f691)
- [L435–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L435-L445) `void CPageABL::OnCbnSelchangeAblComboPtype()` → [`OnCbnSelchangeAblComboPtype`](../../symbols/1b.md#sym-1b68b54f5ea86c3cb0d1fe882eba0310eae1103c)
- [L447–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L447-L457) `void CPageABL::OnCbnSelchangeAblComboSlotb()` → [`OnCbnSelchangeAblComboSlotb`](../../symbols/41.md#sym-41543634c32cb9057a314b9480f2fea17a0b54ac)
- [L459–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L459-L463) `void CPageABL::OnBnClickedAblButtonAnimPlay()` → [`OnBnClickedAblButtonAnimPlay`](../../symbols/4a.md#sym-4a332bf78fd3b59a3d89f3cb8bc75fc9a9ba3815)
- [L465–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L465-L474) `void CPageABL::OnBnClickedAblButtonAnimStop()` → [`OnBnClickedAblButtonAnimStop`](../../symbols/ff.md#sym-fff72e1d082da3acc416101548b06d51e9f354c9)
- [L476–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L476-L481) `void CPageABL::OnBnClickedAblButtonManualMat1()` → [`OnBnClickedAblButtonManualMat1`](../../symbols/cb.md#sym-cb951499f6d1cdfa8d0d5c30b616e140bcb618ca)
- [L483–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L483-L488) `void CPageABL::OnBnClickedAblButtonManualMat2()` → [`OnBnClickedAblButtonManualMat2`](../../symbols/f1.md#sym-f134e3af922b8d91936a385e6bc117c525bcc219)
- [L490–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L490-L493) `void CPageABL::OnBnClickedAblButtonTestMat1()` → [`OnBnClickedAblButtonTestMat1`](../../symbols/fa.md#sym-fa51dd32072ed01851b41cea7e43d6b117461a20)
- [L495–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L495-L498) `void CPageABL::OnBnClickedAblButtonTestMat2()` → [`OnBnClickedAblButtonTestMat2`](../../symbols/a6.md#sym-a6a727fcacb228b4509488729a2d9084f3020677)
- [L500–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L500-L504) `void CPageABL::OnBnClickedAblButtonSaveMat1()` → [`OnBnClickedAblButtonSaveMat1`](../../symbols/af.md#sym-afc7db27a1ad261d29256610771f5bc56e487bd8)
- [L506–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L506-L510) `void CPageABL::OnBnClickedAblButtonSaveMat2()` → [`OnBnClickedAblButtonSaveMat2`](../../symbols/32.md#sym-32b783c9c8627d6b169dfffdec21ecdffaf937b5)
- [L512–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L512-L515) `void CPageABL::OnBnClickedAblButtonCancelMat1()` → [`OnBnClickedAblButtonCancelMat1`](../../symbols/39.md#sym-399b3d91ac8b4b2a6e1c73d36bab059237f55e08)
- [L517–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L517-L520) `void CPageABL::OnBnClickedAblButtonCancelMat2()` → [`OnBnClickedAblButtonCancelMat2`](../../symbols/f2.md#sym-f209005702ad53d92aac1d9a76a4b067fff326aa)
- [L522–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L522-L550) `void CPageABL::ManualMatrixReset1()` → [`ManualMatrixReset1`](../../symbols/47.md#sym-47188c1c37ce16bd79aec2e551b926ea9edc2b01)
- [L552–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L552-L579) `void CPageABL::ManualMatrixShow1()` → [`ManualMatrixShow1`](../../symbols/81.md#sym-811849cbf01c8f4cee16320cc7369d325c9fe5fe)
- [L581–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L581-L594) `void CPageABL::ManualMatrixSave1()` → [`ManualMatrixSave1`](../../symbols/55.md#sym-553e48fdd124a95ac0d7904389434e1ab5f9c931)
- [L596–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L596-L624) `void CPageABL::ManualMatrixReset2()` → [`ManualMatrixReset2`](../../symbols/eb.md#sym-eb7ecb93047f7a46d1a15eeee81bea1763582910)
- [L626–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L626-L653) `void CPageABL::ManualMatrixShow2()` → [`ManualMatrixShow2`](../../symbols/d8.md#sym-d842aa7429346b7414dcb7541e4803ef49159825)
- [L655–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L655-L668) `void CPageABL::ManualMatrixSave2()` → [`ManualMatrixSave2`](../../symbols/e3.md#sym-e3ff14ee15a9aeb2c4e850a52d3c7a76c0b18174)


### CPageABL::CPageABL — [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L18-L27)

`CPageABL::CPageABL(LOGFONT logfont) : CPropertyPage(CPageABL::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L24) **assignment_expression** `m_bDlgInit = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L25) **assignment_expression** `m_pFont = new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L25) **new_expression** `new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L26) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`


### CPageABL::~CPageABL — [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L29-L32)

`CPageABL::~CPageABL()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L31) **call_expression** `SAFE_DELETE( m_pFont )`


### CPageABL::DoDataExchange — [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L34-L37)

`void CPageABL::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L36) **call_expression** `CPropertyPage::DoDataExchange(pDX)`


### CPageABL::OnInitDialog — [L70–96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L70-L96)

`BOOL CPageABL::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L72) **call_expression** `CPropertyPage::OnInitDialog()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L73) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L74) **assignment_expression** `m_bDlgInit = TRUE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L77) **binary_expression** `i<PIECE_SIZE`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L77) **for_statement** `for( int i=0; i<PIECE_SIZE; ++i )`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L77) **init_declarator** `i=0`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L77) **update_expression** `++i`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L79) **assignment_expression** `strPIECE[i] = SKINTYPE_STRING::m_szPIECETYPE[i]`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L83) **binary_expression** `i<EMPEACE_WEAPON_SIZE`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L83) **for_statement** `for( int i=0; i<EMPEACE_WEAPON_SIZE; ++i )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L83) **init_declarator** `i=0`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L83) **update_expression** `++i`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L85) **assignment_expression** `strSLOT[i] = SKINTYPE_STRING::m_szWHEREBACKTYPE[i]`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L88) **call_expression** `SetWin_Combo_Init ( this, IDC_ABL_COMBO_STRIKE, strPIECE, PIECE_SIZE )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L89) **call_expression** `SetWin_Combo_Init ( this, IDC_ABL_COMBO_PTYPE, strPIECE, PIECE_SIZE )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L90) **call_expression** `SetWin_Combo_Init ( this, IDC_ABL_COMBO_SLOTB, strSLOT, EMPEACE_WEAPON_SIZE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L93) **call_expression** `ResetTool()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L95) **return_statement** `return TRUE;`


### CPageABL::ResetTool — [L98–161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L98-L161)

`void CPageABL::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L100) **assignment_expression** `m_pSkin = NULL`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L101) **assignment_expression** `m_pData = NULL`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L103) **call_expression** `SetWin_Text( this, IDC_EDIT_ABL_FILENAME, "<string>" )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L105) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_STRIKE, 0 )`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L106) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_PTYPE, 0 )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L107) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_SLOTB, 0 )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L109) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_SKELETON, "<string>" )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L110) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_BONEDATA, "<string>" )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L111) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_MASKP, "<string>" )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L112) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_BONELINK, "<string>" )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L114) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_1, 0.0f )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L115) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_1, 0.0f )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L116) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_1, 0.0f )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L117) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_1, 0.0f )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L118) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_1, 0.0f )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L119) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_1, 0.0f )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L120) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_1, 1.0f )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L121) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_1, 1.0f )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L122) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_1, 1.0f )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L124) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_2, 0.0f )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L125) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_2, 0.0f )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L126) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_2, 0.0f )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L127) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_2, 0.0f )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L128) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_2, 0.0f )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L129) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_2, 0.0f )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L130) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_2, 1.0f )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L131) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_2, 1.0f )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L132) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_2, 1.0f )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L134) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_1, FALSE )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L135) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_1, FALSE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L136) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_1, FALSE )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L137) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_1, FALSE )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L138) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_1, FALSE )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L139) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_1, FALSE )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L140) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_1, FALSE )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L141) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_1, FALSE )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L142) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_1, FALSE )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L144) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_2, FALSE )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L145) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_2, FALSE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L146) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_2, FALSE )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L147) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_2, FALSE )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L148) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_2, FALSE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L149) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_2, FALSE )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L150) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_2, FALSE )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L151) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_2, FALSE )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L152) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_2, FALSE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L154) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_1, FALSE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L155) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_1, FALSE )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L156) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_1, FALSE )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L158) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_2, FALSE )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L159) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_2, FALSE )`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L160) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_2, FALSE )`


### CPageABL::OnBnClickedButtonAblNew — [L163–172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L163-L172)

`void CPageABL::OnBnClickedButtonAblNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L165) **call_expression** `CEditorSkinCharView::GetView()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L165) **call_expression** `CEditorSkinCharView::GetView()->ABLNew()`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L167) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pAttBone`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L167) **call_expression** `CEditorSkinCharView::GetView()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L168) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pAttBoneLink`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L168) **call_expression** `CEditorSkinCharView::GetView()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L170) **binary_expression** `m_pSkin && m_pData`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L170) **if_statement** `if ( m_pSkin && m_pData )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L171) **call_expression** `DataShow()`


### CPageABL::OnBnClickedButtonAblLoad — [L174–190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L174-L190)

`void CPageABL::OnBnClickedButtonAblLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L176) **init_declarator** `szFilter = "<string>"`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L177) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L177) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L178) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L178) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L178) **call_expression** `DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L179) **binary_expression** `dlg.DoModal() != IDOK`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L179) **call_expression** `dlg.DoModal()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L179) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L179) **return_statement** `return;`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181) **call_expression** `CEditorSkinCharView::GetView()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181) **call_expression** `CEditorSkinCharView::GetView()->ABLLoad( dlg.GetFileName().GetString() )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181) **call_expression** `dlg.GetFileName()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181) **call_expression** `dlg.GetFileName().GetString()`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181) **init_declarator** `bOK = CEditorSkinCharView::GetView()->ABLLoad( dlg.GetFileName().GetString() )`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L182) **if_statement** `if ( bOK )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L184) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pAttBone`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L184) **call_expression** `CEditorSkinCharView::GetView()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L185) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pAttBoneLink`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L185) **call_expression** `CEditorSkinCharView::GetView()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L187) **binary_expression** `m_pSkin && m_pData`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L187) **if_statement** `if ( m_pSkin && m_pData )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L188) **call_expression** `DataShow()`


### CPageABL::OnBnClickedButtonAblSave — [L192–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L192-L236)

`void CPageABL::OnBnClickedButtonAblSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L194) **if_statement** `if( !m_pData )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L194) **return_statement** `return;`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L194) **unary_expression** `!m_pData`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L195) **if_statement** `if( !m_pSkin )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L195) **return_statement** `return;`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L195) **unary_expression** `!m_pSkin`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197) **call_expression** `m_pData->GetData()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197) **call_expression** `m_pData->GetData()->GetSkeleton()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197) **if_statement** `if( !m_pData->GetData()->GetSkeleton() )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197) **unary_expression** `!m_pData->GetData()->GetSkeleton()`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L199) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L199) **call_expression** `GetSafeHwnd()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L200) **return_statement** `return;`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L203) **if_statement** `if( !m_pSkin->m_pSkeletonLink )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L203) **unary_expression** `!m_pSkin->m_pSkeletonLink`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L205) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L205) **call_expression** `GetSafeHwnd()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L206) **return_statement** `return;`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L209) **binary_expression** `m_pData->m_strAttBoneData.size() == 0`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L209) **call_expression** `m_pData->m_strAttBoneData.size()`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L209) **if_statement** `if ( m_pData->m_strAttBoneData.size() == 0 )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L211) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L211) **call_expression** `GetSafeHwnd()`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L212) **return_statement** `return;`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L215) **binary_expression** `m_pData->m_strBoneTrans.size() == 0`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L215) **call_expression** `m_pData->m_strBoneTrans.size()`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L215) **if_statement** `if ( m_pData->m_strBoneTrans.size() == 0 )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L217) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L217) **call_expression** `GetSafeHwnd()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L218) **return_statement** `return;`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L222) **assignment_expression** `m_pData->m_affBoneTrans = *m_pSkin->m_affBoneTrans.m_pAffineParts`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L223) **assignment_expression** `m_pData->m_affPeaceZone = *m_pSkin->m_affPeaceZone.m_pAffineParts`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L225) **init_declarator** `szFilter = "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L226) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L226) **call_expression** `m_pData->GetFileName()`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L226) **init_declarator** `dlg(FALSE,"<string>", m_pData->GetFileName(), OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L227) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L227) **call_expression** `DxAttBoneLinkContainer::GetInstance()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L227) **call_expression** `DxAttBoneLinkContainer::GetInstance().GetPath()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L228) **binary_expression** `dlg.DoModal() != IDOK`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L228) **call_expression** `dlg.DoModal()`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L228) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L228) **return_statement** `return;`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230) **call_expression** `CEditorSkinCharView::GetView()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230) **call_expression** `CEditorSkinCharView::GetView()->ABLSave( dlg.GetFileName().GetString() )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230) **call_expression** `dlg.GetFileName()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230) **call_expression** `dlg.GetFileName().GetString()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230) **init_declarator** `bOK = CEditorSkinCharView::GetView()->ABLSave( dlg.GetFileName().GetString() )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L231) **if_statement** `if ( bOK )`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L233) **binary_expression** `m_pSkin && m_pData`
- [L233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L233) **if_statement** `if ( m_pSkin && m_pData )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L234) **call_expression** `DataShow()`


### CPageABL::DataShow — [L238–259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L238-L259)

`void CPageABL::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L240) **if_statement** `if ( !m_pData )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L240) **return_statement** `return;`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L240) **unary_expression** `!m_pData`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L242) **call_expression** `SetWin_Text( this, IDC_EDIT_ABL_FILENAME, m_pData->GetFileName() )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L242) **call_expression** `m_pData->GetFileName()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L244) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_STRIKE, m_pData->m_emPieceStrike )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L245) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_PTYPE, m_pData->m_emPieceType )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L246) **call_expression** `SetWin_Combo_Sel( this, IDC_ABL_COMBO_SLOTB, m_pData->m_emWeaponWhereBack )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L248) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_SKELETON, m_pData->m_strSkeleton.c_str() )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L248) **call_expression** `m_pData->m_strSkeleton.c_str()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L249) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_BONEDATA, m_pData->m_strAttBoneData.c_str() )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L249) **call_expression** `m_pData->m_strAttBoneData.c_str()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L251) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_MASKP, m_pData->m_strMaskPiece.c_str() )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L251) **call_expression** `m_pData->m_strMaskPiece.c_str()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L252) **call_expression** `SetWin_Text( this, IDC_ABL_EDIT_BONELINK, m_pData->m_strBoneTrans.c_str() )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L252) **call_expression** `m_pData->m_strBoneTrans.c_str()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L255) **call_expression** `CEditorSkinCharView::GetView()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L255) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( FALSE )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L257) **call_expression** `ManualMatrixReset1()`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L258) **call_expression** `ManualMatrixReset2()`


### CPageABL::OnBnClickedAblButtonSkeleton — [L261–291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L261-L291)

`void CPageABL::OnBnClickedAblButtonSkeleton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L263) **if_statement** `if ( !m_pSkin )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L263) **return_statement** `return;`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L263) **unary_expression** `!m_pSkin`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L264) **if_statement** `if ( !m_pData )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L264) **return_statement** `return;`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L264) **unary_expression** `!m_pData`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L266) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L266) **call_expression** `GetSafeHwnd()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L266) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L267) **binary_expression** `nRETURN != IDYES`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L267) **if_statement** `if ( nRETURN != IDYES )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L267) **return_statement** `return;`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L269) **init_declarator** `szFilterInput = "<string>"`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L270) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L270) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput, this )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L271) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxBoneCollector::GetInstance().GetPath()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L271) **call_expression** `DxBoneCollector::GetInstance()`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L271) **call_expression** `DxBoneCollector::GetInstance().GetPath()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L272) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L272) **call_expression** `dlgInput.DoModal()`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L272) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L272) **return_statement** `return;`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L274) **call_expression** `dlgInput.GetFileName()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L274) **init_declarator** `strSkeleton = dlgInput.GetFileName()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **call_expression** `CEditorSkinCharView::GetView()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **call_expression** `DxBoneCollector::GetInstance()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **call_expression** `DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **call_expression** `strSkeleton.c_str()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275) **init_declarator** `* pSkeleton = DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L276) **if_statement** `if ( pSkeleton )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L278) **assignment_expression** `m_pSkin->m_pSkeletonLink = pSkeleton`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L279) **assignment_expression** `m_pSkin->m_strSkeletonLink = pSkeleton->szXFileName`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L280) **assignment_expression** `m_pData->m_strSkeleton = pSkeleton->szXFileName`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L282) **assignment_expression** `m_pData->m_strBoneTrans = "<string>"`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L283) **assignment_expression** `m_pSkin->m_strBoneTrans = "<string>"`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L285) **assignment_expression** `m_pSkin->m_strMaskPiece = "<string>"`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L286) **assignment_expression** `m_pData->m_strMaskPiece = "<string>"`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L287) **assignment_expression** `CEditorSkinCharView::GetView()->m_pMaskPiece = NULL`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L287) **call_expression** `CEditorSkinCharView::GetView()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L289) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonBonedata — [L293–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L293-L317)

`void CPageABL::OnBnClickedAblButtonBonedata()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L295) **init_declarator** `szFilter = "<string>"`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L296) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L296) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L297) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxAttBoneDataContainer::GetInstance().GetPath()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L297) **call_expression** `DxAttBoneDataContainer::GetInstance()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L297) **call_expression** `DxAttBoneDataContainer::GetInstance().GetPath()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L298) **binary_expression** `dlg.DoModal() != IDOK`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L298) **call_expression** `dlg.DoModal()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L298) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L298) **return_statement** `return;`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **call_expression** `CEditorSkinCharView::GetView()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **call_expression** `DxAttBoneDataContainer::GetInstance()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **call_expression** `DxAttBoneDataContainer::GetInstance().LoadData( dlg.GetFileName(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **call_expression** `dlg.GetFileName()`
- [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300) **init_declarator** `* pData = DxAttBoneDataContainer::GetInstance().LoadData( dlg.GetFileName(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L301) **if_statement** `if ( pData )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L303) **call_expression** `m_pData->SetData( pData )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L304) **call_expression** `CEditorSkinCharView::GetView()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L304) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L304) **call_expression** `m_pSkin->SetCharData( m_pData, CEditorSkinCharView::GetView()->Get3DDevice(), 0, TRUE )`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306) **call_expression** `CEditorSkinCharView::GetView()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306) **call_expression** `m_pSkin->InitDeviceObjects( CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L307) **call_expression** `CEditorSkinCharView::GetView()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L307) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L307) **call_expression** `m_pSkin->RestoreDeviceObjects( CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L308) **call_expression** `m_pSkin->DEFAULTANI()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L309) **call_expression** `m_pSkin->ResetAnimationCore()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L311) **binary_expression** `m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L311) **call_expression** `m_pSkin->GetSkeleton()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L311) **if_statement** `if ( m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L312) **call_expression** `m_pSkin->GetSkeleton()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L312) **call_expression** `m_pSkin->GetSkeleton()->pBoneRoot->ResetBone()`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L314) **binary_expression** `m_pSkin && m_pData`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L314) **if_statement** `if ( m_pSkin && m_pData )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L315) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonMaskp — [L319–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L319-L340)

`void CPageABL::OnBnClickedAblButtonMaskp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L321) **if_statement** `if ( !m_pSkin )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L321) **return_statement** `return;`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L321) **unary_expression** `!m_pSkin`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L322) **if_statement** `if ( !m_pData )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L322) **return_statement** `return;`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L322) **unary_expression** `!m_pData`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L324) **init_declarator** `szFilterInput = "<string>"`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L325) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L325) **init_declarator** `dlg(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L326) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinPieceContainer::GetInstance().GetPath()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L326) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L326) **call_expression** `DxSkinPieceContainer::GetInstance().GetPath()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L327) **binary_expression** `dlg.DoModal() != IDOK`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L327) **call_expression** `dlg.DoModal()`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L327) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L327) **return_statement** `return;`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **call_expression** `CEditorSkinCharView::GetView()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **call_expression** `DxSkinPieceContainer::GetInstance().LoadPiece( dlg.GetFileName(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **call_expression** `dlg.GetFileName()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329) **init_declarator** `pPiece = DxSkinPieceContainer::GetInstance().LoadPiece( dlg.GetFileName(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L330) **if_statement** `if ( pPiece )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L332) **assignment_expression** `m_pSkin->m_strMaskPiece = pPiece->m_szFileName`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L333) **assignment_expression** `m_pData->m_strMaskPiece = pPiece->m_szFileName`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L335) **assignment_expression** `CEditorSkinCharView::GetView()->m_pMaskPiece = pPiece`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L335) **call_expression** `CEditorSkinCharView::GetView()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L337) **binary_expression** `m_pSkin && m_pData`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L337) **if_statement** `if ( m_pSkin && m_pData )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L338) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonBonelink — [L342–356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L342-L356)

`void CPageABL::OnBnClickedAblButtonBonelink()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L344) **if_statement** `if ( !m_pSkin )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L344) **return_statement** `return;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L344) **unary_expression** `!m_pSkin`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L345) **if_statement** `if ( !m_pData )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L345) **return_statement** `return;`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L345) **unary_expression** `!m_pData`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L347) **call_expression** `g_strPICK_BONE.size()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L347) **if_statement** `if ( !g_strPICK_BONE.size() )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L347) **return_statement** `return;`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L347) **unary_expression** `!g_strPICK_BONE.size()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349) **call_expression** `GetSafeHwnd()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349) **call_expression** `g_strPICK_BONE.c_str()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L350) **binary_expression** `nRETURN != IDYES`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L350) **if_statement** `if ( nRETURN != IDYES )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L350) **return_statement** `return;`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L352) **assignment_expression** `m_pSkin->m_strBoneTrans = g_strPICK_BONE.c_str()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L352) **call_expression** `g_strPICK_BONE.c_str()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L353) **assignment_expression** `m_pData->m_strBoneTrans = g_strPICK_BONE.c_str()`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L353) **call_expression** `g_strPICK_BONE.c_str()`
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L355) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonEditmat1 — [L358–374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L358-L374)

`void CPageABL::OnBnClickedAblButtonEditmat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L360) **if_statement** `if( !m_pSkin )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L360) **return_statement** `return;`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L360) **unary_expression** `!m_pSkin`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L362) **call_expression** `CEditorSkinCharView::GetView()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L362) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( TRUE )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L363) **call_expression** `CEditorSkinCharView::GetView()`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L363) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetAffineMatrix( &m_pSkin->m_affBoneTrans )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L364) **assignment_expression** `CEditorSkinCharView::GetView()->m_bAniAttack = TRUE`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L364) **call_expression** `CEditorSkinCharView::GetView()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L366) **if_statement** `if ( m_pSkin->m_pSkeletonLink )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L368) **call_expression** `m_pSkin->m_pSkeletonLink->FindBone ( m_pSkin->m_strBoneTrans.c_str() )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L368) **call_expression** `m_pSkin->m_strBoneTrans.c_str()`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L368) **init_declarator** `*pBoneCur = m_pSkin->m_pSkeletonLink->FindBone ( m_pSkin->m_strBoneTrans.c_str() )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L369) **if_statement** `if ( pBoneCur )`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L370) **call_expression** `CEditorSkinCharView::GetView()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L370) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetFrameMatrix( pBoneCur->matCombined )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L373) **call_expression** `ManualMatrixReset1()`


### CPageABL::OnBnClickedAblButtonEditmat2 — [L376–392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L376-L392)

`void CPageABL::OnBnClickedAblButtonEditmat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L378) **if_statement** `if( !m_pSkin )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L378) **return_statement** `return;`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L378) **unary_expression** `!m_pSkin`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L380) **call_expression** `CEditorSkinCharView::GetView()`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L380) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( TRUE )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L381) **call_expression** `CEditorSkinCharView::GetView()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L381) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetAffineMatrix( &m_pSkin->m_affPeaceZone )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L382) **assignment_expression** `CEditorSkinCharView::GetView()->m_bAniAttack = FALSE`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L382) **call_expression** `CEditorSkinCharView::GetView()`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L384) **if_statement** `if ( m_pSkin->m_pSkeletonLink )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L386) **call_expression** `m_pSkin->m_pSkeletonLink->FindBone ( SKINTYPE_STRING::m_szWHEREBACKTYPE[ m_pSkin->m_emWeaponWhereBack ] )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L386) **init_declarator** `*pBoneCur = m_pSkin->m_pSkeletonLink->FindBone ( SKINTYPE_STRING::m_szWHEREBACKTYPE[ m_pSkin->m_emWeaponWhereBack ] )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L387) **if_statement** `if ( pBoneCur )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L388) **call_expression** `CEditorSkinCharView::GetView()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L388) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetFrameMatrix( pBoneCur->matCombined )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L391) **call_expression** `ManualMatrixReset2()`


### CPageABL::OnBnClickedAblButtonResetMat01 — [L394–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L394-L400)

`void CPageABL::OnBnClickedAblButtonResetMat01()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L396) **if_statement** `if( !m_pSkin )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L396) **return_statement** `return;`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L396) **unary_expression** `!m_pSkin`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L397) **call_expression** `m_pSkin->m_affBoneTrans.UseAffineMatrix()`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L399) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonResetMat02 — [L402–408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L402-L408)

`void CPageABL::OnBnClickedAblButtonResetMat02()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L404) **if_statement** `if( !m_pSkin )`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L404) **return_statement** `return;`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L404) **unary_expression** `!m_pSkin`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L405) **call_expression** `m_pSkin->m_affPeaceZone.UseAffineMatrix()`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L407) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonMaskpReset — [L410–421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L410-L421)

`void CPageABL::OnBnClickedAblButtonMaskpReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L412) **if_statement** `if ( !m_pSkin )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L412) **return_statement** `return;`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L412) **unary_expression** `!m_pSkin`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L413) **if_statement** `if ( !m_pData )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L413) **return_statement** `return;`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L413) **unary_expression** `!m_pData`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L415) **assignment_expression** `m_pSkin->m_strMaskPiece = "<string>"`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L416) **assignment_expression** `m_pData->m_strMaskPiece = "<string>"`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L418) **assignment_expression** `CEditorSkinCharView::GetView()->m_pMaskPiece = NULL`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L418) **call_expression** `CEditorSkinCharView::GetView()`
- [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L420) **call_expression** `DataShow()`


### CPageABL::OnCbnSelchangeAblComboStrike — [L423–433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L423-L433)

`void CPageABL::OnCbnSelchangeAblComboStrike()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L425) **if_statement** `if ( !m_pSkin )`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L425) **return_statement** `return;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L425) **unary_expression** `!m_pSkin`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L426) **if_statement** `if ( !m_pData )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L426) **return_statement** `return;`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L426) **unary_expression** `!m_pData`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L428) **call_expression** `GetWin_Combo_Sel( this, IDC_ABL_COMBO_STRIKE )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L428) **call_expression** `static_cast<EMPIECECHAR>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_STRIKE ) )`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L428) **init_declarator** `emPIECE = static_cast<EMPIECECHAR>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_STRIKE ) )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L429) **assignment_expression** `m_pSkin->m_emPieceStrike = emPIECE`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L430) **assignment_expression** `m_pData->m_emPieceStrike = emPIECE`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L432) **call_expression** `DataShow()`


### CPageABL::OnCbnSelchangeAblComboPtype — [L435–445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L435-L445)

`void CPageABL::OnCbnSelchangeAblComboPtype()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L437) **if_statement** `if ( !m_pSkin )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L437) **return_statement** `return;`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L437) **unary_expression** `!m_pSkin`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L438) **if_statement** `if ( !m_pData )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L438) **return_statement** `return;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L438) **unary_expression** `!m_pData`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L440) **call_expression** `GetWin_Combo_Sel( this, IDC_ABL_COMBO_PTYPE )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L440) **call_expression** `static_cast<EMPIECECHAR>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_PTYPE ) )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L440) **init_declarator** `emPIECE = static_cast<EMPIECECHAR>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_PTYPE ) )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L441) **assignment_expression** `m_pSkin->m_emPieceType = emPIECE`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L442) **assignment_expression** `m_pData->m_emPieceType = emPIECE`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L444) **call_expression** `DataShow()`


### CPageABL::OnCbnSelchangeAblComboSlotb — [L447–457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L447-L457)

`void CPageABL::OnCbnSelchangeAblComboSlotb()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L449) **if_statement** `if ( !m_pSkin )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L449) **return_statement** `return;`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L449) **unary_expression** `!m_pSkin`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L450) **if_statement** `if ( !m_pData )`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L450) **return_statement** `return;`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L450) **unary_expression** `!m_pData`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L452) **call_expression** `GetWin_Combo_Sel( this, IDC_ABL_COMBO_SLOTB )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L452) **call_expression** `static_cast<EMPEACEZONEWEAPON>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_SLOTB ) )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L452) **init_declarator** `emZone = static_cast<EMPEACEZONEWEAPON>( GetWin_Combo_Sel( this, IDC_ABL_COMBO_SLOTB ) )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L453) **assignment_expression** `m_pSkin->m_emWeaponWhereBack = emZone`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L454) **assignment_expression** `m_pData->m_emWeaponWhereBack = emZone`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L456) **call_expression** `DataShow()`


### CPageABL::OnBnClickedAblButtonAnimPlay — [L459–463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L459-L463)

`void CPageABL::OnBnClickedAblButtonAnimPlay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L461) **if_statement** `if ( !m_pSkin )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L461) **return_statement** `return;`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L461) **unary_expression** `!m_pSkin`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L462) **call_expression** `m_pSkin->DEFAULTANI()`


### CPageABL::OnBnClickedAblButtonAnimStop — [L465–474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L465-L474)

`void CPageABL::OnBnClickedAblButtonAnimStop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L467) **if_statement** `if ( !m_pSkin )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L467) **return_statement** `return;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L467) **unary_expression** `!m_pSkin`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L469) **call_expression** `m_pSkin->ResetAnimationCore()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L471) **binary_expression** `m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L471) **call_expression** `m_pSkin->GetSkeleton()`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L471) **if_statement** `if ( m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot )`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L472) **call_expression** `m_pSkin->GetSkeleton()`
- [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L472) **call_expression** `m_pSkin->GetSkeleton()->pBoneRoot->ResetBone()`


### CPageABL::OnBnClickedAblButtonManualMat1 — [L476–481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L476-L481)

`void CPageABL::OnBnClickedAblButtonManualMat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L478) **call_expression** `CEditorSkinCharView::GetView()`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L478) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( FALSE )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L479) **assignment_expression** `CEditorSkinCharView::GetView()->m_bAniAttack = TRUE`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L479) **call_expression** `CEditorSkinCharView::GetView()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L480) **call_expression** `ManualMatrixShow1()`


### CPageABL::OnBnClickedAblButtonManualMat2 — [L483–488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L483-L488)

`void CPageABL::OnBnClickedAblButtonManualMat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L485) **call_expression** `CEditorSkinCharView::GetView()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L485) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( FALSE )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L486) **assignment_expression** `CEditorSkinCharView::GetView()->m_bAniAttack = FALSE`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L486) **call_expression** `CEditorSkinCharView::GetView()`
- [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L487) **call_expression** `ManualMatrixShow2()`


### CPageABL::OnBnClickedAblButtonTestMat1 — [L490–493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L490-L493)

`void CPageABL::OnBnClickedAblButtonTestMat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L492) **call_expression** `ManualMatrixSave1()`


### CPageABL::OnBnClickedAblButtonTestMat2 — [L495–498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L495-L498)

`void CPageABL::OnBnClickedAblButtonTestMat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L497) **call_expression** `ManualMatrixSave2()`


### CPageABL::OnBnClickedAblButtonSaveMat1 — [L500–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L500-L504)

`void CPageABL::OnBnClickedAblButtonSaveMat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L502) **call_expression** `ManualMatrixSave1()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L503) **call_expression** `ManualMatrixReset1()`


### CPageABL::OnBnClickedAblButtonSaveMat2 — [L506–510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L506-L510)

`void CPageABL::OnBnClickedAblButtonSaveMat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L508) **call_expression** `ManualMatrixSave2()`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L509) **call_expression** `ManualMatrixReset2()`


### CPageABL::OnBnClickedAblButtonCancelMat1 — [L512–515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L512-L515)

`void CPageABL::OnBnClickedAblButtonCancelMat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L514) **call_expression** `ManualMatrixReset1()`


### CPageABL::OnBnClickedAblButtonCancelMat2 — [L517–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L517-L520)

`void CPageABL::OnBnClickedAblButtonCancelMat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L519) **call_expression** `ManualMatrixReset2()`


### CPageABL::ManualMatrixReset1 — [L522–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L522-L550)

`void CPageABL::ManualMatrixReset1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L524) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_1, FALSE )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L525) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_1, FALSE )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L526) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_1, FALSE )`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L527) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_1, FALSE )`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L528) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_1, FALSE )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L529) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_1, FALSE )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L530) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_1, FALSE )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L531) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_1, FALSE )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L532) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_1, FALSE )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L534) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_1, FALSE )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L535) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_1, FALSE )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L536) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_1, FALSE )`
- [L538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L538) **if_statement** `if ( m_pSkin )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L540) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.x )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L541) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.y )`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L542) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.z )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L543) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.x )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L544) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.y )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L545) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.z )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L546) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.x )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L547) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.y )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L548) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.z )`


### CPageABL::ManualMatrixShow1 — [L552–579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L552-L579)

`void CPageABL::ManualMatrixShow1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L554) **if_statement** `if ( !m_pSkin )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L554) **return_statement** `return;`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L554) **unary_expression** `!m_pSkin`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L556) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.x )`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L557) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.y )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L558) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.z )`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L559) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.x )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L560) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.y )`
- [L561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L561) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.z )`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L562) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.x )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L563) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.y )`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L564) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_1, m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.z )`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L566) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_1, TRUE )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L567) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_1, TRUE )`
- [L568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L568) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_1, TRUE )`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L569) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_1, TRUE )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L570) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_1, TRUE )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L571) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_1, TRUE )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L572) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_1, TRUE )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L573) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_1, TRUE )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L574) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_1, TRUE )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L576) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_1, TRUE )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L577) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_1, TRUE )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L578) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_1, TRUE )`


### CPageABL::ManualMatrixSave1 — [L581–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L581-L594)

`void CPageABL::ManualMatrixSave1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L583) **if_statement** `if ( !m_pSkin )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L583) **return_statement** `return;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L583) **unary_expression** `!m_pSkin`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L585) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_1 )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L585) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_1 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L586) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_1 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L586) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_1 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L587) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vTrans.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_1 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L587) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_1 )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L588) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_1 )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L588) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_1 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L589) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_1 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L589) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_1 )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L590) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vRotate.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_1 )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L590) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_1 )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L591) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_1 )`
- [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L591) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_1 )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L592) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_1 )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L592) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_1 )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L593) **assignment_expression** `m_pSkin->m_affBoneTrans.m_pAffineParts->vScale.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_1 )`
- [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L593) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_1 )`


### CPageABL::ManualMatrixReset2 — [L596–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L596-L624)

`void CPageABL::ManualMatrixReset2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L598) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_2, FALSE )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L599) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_2, FALSE )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L600) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_2, FALSE )`
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L601) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_2, FALSE )`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L602) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_2, FALSE )`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L603) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_2, FALSE )`
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L604) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_2, FALSE )`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L605) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_2, FALSE )`
- [L606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L606) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_2, FALSE )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L608) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_2, FALSE )`
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L609) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_2, FALSE )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L610) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_2, FALSE )`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L612) **if_statement** `if ( m_pSkin )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L614) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.x )`
- [L615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L615) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.y )`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L616) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.z )`
- [L617](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L617) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.x )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L618) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.y )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L619) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.z )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L620) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.x )`
- [L621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L621) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.y )`
- [L622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L622) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.z )`


### CPageABL::ManualMatrixShow2 — [L626–653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L626-L653)

`void CPageABL::ManualMatrixShow2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L628) **if_statement** `if ( !m_pSkin )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L628) **return_statement** `return;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L628) **unary_expression** `!m_pSkin`
- [L630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L630) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.x )`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L631) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.y )`
- [L632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L632) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.z )`
- [L633](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L633) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.x )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L634) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.y )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L635) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.z )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L636) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.x )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L637) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.y )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L638) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_2, m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.z )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L640) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_2, TRUE )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L641) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_2, TRUE )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L642) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_2, TRUE )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L643) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_2, TRUE )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L644) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_2, TRUE )`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L645) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_2, TRUE )`
- [L646](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L646) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_X_2, TRUE )`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L647) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Y_2, TRUE )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L648) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_SCALE_Z_2, TRUE )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L650) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_TEST_MAT_2, TRUE )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L651) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_SAVE_MAT_2, TRUE )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L652) **call_expression** `SetWin_Enable( this, IDC_ABL_BUTTON_CANCEL_MAT_2, TRUE )`


### CPageABL::ManualMatrixSave2 — [L655–668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L655-L668)

`void CPageABL::ManualMatrixSave2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L657) **if_statement** `if ( !m_pSkin )`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L657) **return_statement** `return;`
- [L657](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L657) **unary_expression** `!m_pSkin`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L659) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_2 )`
- [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L659) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_2 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L660) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_2 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L660) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_2 )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L661) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vTrans.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_2 )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L661) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_2 )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L662) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_2 )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L662) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_2 )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L663) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_2 )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L663) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_2 )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L664) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vRotate.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_2 )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L664) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_2 )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L665) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.x = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_2 )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L665) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_X_2 )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L666) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.y = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_2 )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L666) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Y_2 )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L667) **assignment_expression** `m_pSkin->m_affPeaceZone.m_pAffineParts->vScale.z = GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_2 )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L667) **call_expression** `GetWin_Num_float( this, IDC_EDIT_MATRIX_SCALE_Z_2 )`


## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CPageABL, CPropertyPage)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L40) **call_expression** `BEGIN_MESSAGE_MAP(CPageABL, CPropertyPage)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ABL_NEW, OnBnClickedButtonAblNew)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ABL_LOAD, OnBnClickedButtonAblLoad)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ABL_SAVE, OnBnClickedButtonAblSave)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L44) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_SKELETON, OnBnClickedAblButtonSkeleton)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L45) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_BONEDATA, OnBnClickedAblButtonBonedata)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_MASKP, OnBnClickedAblButtonMaskp)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_BONELINK, OnBnClickedAblButtonBonelink)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_EDITMAT_1, OnBnClickedAblButtonEditmat1)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_EDITMAT_2, OnBnClickedAblButtonEditmat2)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_RESET_MAT01, OnBnClickedAblButtonResetMat01)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_RESET_MAT02, OnBnClickedAblButtonResetMat02)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_MASKP_RESET, OnBnClickedAblButtonMaskpReset)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L53) **call_expression** `ON_CBN_SELCHANGE(IDC_ABL_COMBO_STRIKE, OnCbnSelchangeAblComboStrike)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L54) **call_expression** `ON_CBN_SELCHANGE(IDC_ABL_COMBO_PTYPE, OnCbnSelchangeAblComboPtype)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L55) **call_expression** `ON_CBN_SELCHANGE(IDC_ABL_COMBO_SLOTB, OnCbnSelchangeAblComboSlotb)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_ANIM_PLAY, OnBnClickedAblButtonAnimPlay)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_ANIM_STOP, OnBnClickedAblButtonAnimStop)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_MANUAL_MAT1, OnBnClickedAblButtonManualMat1)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_MANUAL_MAT2, OnBnClickedAblButtonManualMat2)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_TEST_MAT_1, OnBnClickedAblButtonTestMat1)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_TEST_MAT_2, OnBnClickedAblButtonTestMat2)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_SAVE_MAT_1, OnBnClickedAblButtonSaveMat1)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_SAVE_MAT_2, OnBnClickedAblButtonSaveMat2)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_CANCEL_MAT_1, OnBnClickedAblButtonCancelMat1)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_ABL_BUTTON_CANCEL_MAT_2, OnBnClickedAblButtonCancelMat2)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L66) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`ABLLoad`](../../symbols/c4.md#sym-c404b7928dc856201d2c07c723d0263691ec8b1c): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181)
- [`ABLNew`](../../symbols/f2.md#sym-f2f257d6a7fa9d6fdd6d300bb44eb23126a5b9f8): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L165)
- [`ABLSave`](../../symbols/26.md#sym-26d8b9d9e671ea842ca6ea7156c5c241372efae0): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L40)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L73)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L26)
- [`DEFAULTANI`](../../symbols/8c.md#sym-8c2158d28990c491cc279e7c7222de81cea513ac): [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L308), [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L462)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L171), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L188), [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L234), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L289), [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L315), [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L338), [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L355), [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L399), [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L407), [L420](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L420), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L432), [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L444), [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L456)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L36)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L179), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L228), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L272), [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L298), [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L327)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L66)
- [`EditSmatSet`](../../symbols/9e.md#sym-9eb57b412554cceed11bdfcece5039e3a9a8b220): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L255), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L362), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L380), [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L478), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L485)
- [`FindBone`](../../symbols/4b.md#sym-4b8cb9f2342dadadfaaf1997c41cb047460bfa18): [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L368), [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L386)
- [`Get3DDevice`](../../symbols/5b.md#sym-5bb4ef4e7bf6da9789badfa860448562eefbf128): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L304), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L307), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L226), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L242), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L274), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L178), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L227), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L271), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L297), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L326), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L178), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L227), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L271), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L297), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L326)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L199), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L205), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L211), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L217), [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L266), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349)
- [`GetSkeleton`](../../symbols/7e.md#sym-7ebc53b9bbe6e90161bd1c96dfa6606cc3f300bf): [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L197), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L311), [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L312), [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L471), [L472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L472)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230)
- [`GetView`](../../symbols/13.md#sym-139b2cc6a1d72b7b357de2e615f90f20d9873446): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L165), [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L167), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L168), [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L181), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L185), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L230), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L255), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275), [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L287), [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300), [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L304), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306), [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L307), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L335), [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L362), [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L363), [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L364), [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L370), [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L380), [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L381), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L382), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L388), [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L418), [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L478), [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L479), [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L485), [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L486)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L428), [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L440), [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L452)
- [`GetWin_Num_float`](../../symbols/cc.md#sym-cc4e7b4f9937d96f0159c294ffe0374c707b0d81): [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L585), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L586), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L587), [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L588), [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L589), [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L590), [L591](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L591), [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L592), [L593](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L593), [L659](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L659), [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L660), [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L661), [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L662), [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L663), [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L664), [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L665), [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L666), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L667)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L16)
- [`InitDeviceObjects`](../../symbols/3e.md#sym-3e35019edbf6bdfa6c2441961a881725dff15757): [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L306)
- [`Load`](../../symbols/dd.md#sym-ddcb77ff769ea54ca622848f6bedd4004fa4f4fa): [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L275)
- [`LoadData`](../../symbols/ec.md#sym-ecda812efd80d328510e3dd298bdb0f6c99e3f94): [L300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L300)
- [`LoadPiece`](../../symbols/be.md#sym-be42e58443a527dbc568976848c16a3e810595c3): [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L329)
- [`ManualMatrixReset1`](../../symbols/47.md#sym-47188c1c37ce16bd79aec2e551b926ea9edc2b01): [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L257), [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L373), [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L503), [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L514)
- [`ManualMatrixReset2`](../../symbols/eb.md#sym-eb7ecb93047f7a46d1a15eeee81bea1763582910): [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L258), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L391), [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L509), [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L519)
- [`ManualMatrixSave1`](../../symbols/55.md#sym-553e48fdd124a95ac0d7904389434e1ab5f9c931): [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L492), [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L502)
- [`ManualMatrixSave2`](../../symbols/e3.md#sym-e3ff14ee15a9aeb2c4e850a52d3c7a76c0b18174): [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L497), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L508)
- [`ManualMatrixShow1`](../../symbols/81.md#sym-811849cbf01c8f4cee16320cc7369d325c9fe5fe): [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L480)
- [`ManualMatrixShow2`](../../symbols/d8.md#sym-d842aa7429346b7414dcb7541e4803ef49159825): [L487](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L487)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L199), [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L205), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L211), [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L217)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L266), [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageABL.cpp#L349)
