# RanSource/EditorSkinChar/PageVCF.cpp — part 1

[Back to file index](PageVCF.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorSkinChar/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L5) `EditorSkinChar.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinChar.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinChar.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L6) `EditorSkinCharView.h` — relative-exact: [RanSource/EditorSkinChar/EditorSkinCharView.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/EditorSkinCharView.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L7) `PageVCF.h` — relative-exact: [RanSource/EditorSkinChar/PageVCF.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L8) `SheetWithTab.h` — relative-exact: [RanSource/EditorSkinChar/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L10) `DlgAniSelect.h` — relative-exact: [RanSource/EditorSkinChar/DlgAniSelect.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/DlgAniSelect.h)


## Types, fields, declarations, enumerators and macros
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L14) **declaration** `extern std::string g_strPICK_BONE;`


## Function list
- [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L18-L27) `CPageVCF::CPageVCF(LOGFONT logfont) : CPropertyPage(CPageVCF::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )` → [`CPageVCF`](../../symbols/25.md#sym-25793bff11092a35d31d3f586bf51e87310ba50a)
- [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L29-L32) `CPageVCF::~CPageVCF()` → [`~CPageVCF`](../../symbols/bc.md#sym-bc0606c9d61533778dc51ac50c44f37e61f0e02b)
- [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L34-L39) `void CPageVCF::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L78–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L78-L99) `BOOL CPageVCF::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L101–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L101-L156) `void CPageVCF::ResetTool()` → [`ResetTool`](../../symbols/6d.md#sym-6deea31f7dc46de6de66e11a1cdc7c84d4dd4163)
- [L158–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L158-L167) `void CPageVCF::OnBnClickedButtonVcfNew()` → [`OnBnClickedButtonVcfNew`](../../symbols/25.md#sym-25c1def609c67e117b417e871dc18ce415e07619)
- [L169–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L169-L185) `void CPageVCF::OnBnClickedButtonVcfLoad()` → [`OnBnClickedButtonVcfLoad`](../../symbols/34.md#sym-34fbda1e14133579369a969b263769e8b295823b)
- [L187–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L187-L230) `void CPageVCF::OnBnClickedButtonVcfSave()` → [`OnBnClickedButtonVcfSave`](../../symbols/76.md#sym-76e0c33593b8fa4633977b5003f40052d1b42c15)
- [L232–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L232-L253) `void CPageVCF::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L255–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L255-L276) `void CPageVCF::DataShowAnim()` → [`DataShowAnim`](../../symbols/b3.md#sym-b39a09d887b2b54e66b94b690189d0ac753dcea2)
- [L278–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L278-L298) `void CPageVCF::DataShowPiece()` → [`DataShowPiece`](../../symbols/c7.md#sym-c79164c312f7908614c57b6d4b9d8187fce7cc20)
- [L300–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L300-L313) `void CPageVCF::ResetAnimation()` → [`ResetAnimation`](../../symbols/4a.md#sym-4a9bf6b44e4eac169dacf2a30f536e67b8a679a0)
- [L315–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L315-L353) `void CPageVCF::OnBnClickedButtonVcfSkeleton()` → [`OnBnClickedButtonVcfSkeleton`](../../symbols/65.md#sym-65addbd0ce94ffd716d1e528d880f1b82eef67d1)
- [L355–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L355-L369) `void CPageVCF::OnBnClickedButtonVcfApply()` → [`OnBnClickedButtonVcfApply`](../../symbols/b2.md#sym-b2ba1948709ede6e963a172ba8094b7edf3597db)
- [L371–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L371-L436) `void CPageVCF::OnBnClickedButtonVcfPieceCps()` → [`OnBnClickedButtonVcfPieceCps`](../../symbols/bb.md#sym-bb48cfa1c1f909b83c08fac1f91876f3877a6abb)
- [L438–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L438-L450) `void CPageVCF::OnBnClickedButtonVcfPieceReset()` → [`OnBnClickedButtonVcfPieceReset`](../../symbols/c6.md#sym-c6d857507ea421243ec65eee36d5d6e9cc4f277d)
- [L452–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L452-L462) `void CPageVCF::OnBnClickedButtonVcfAnimPlay()` → [`OnBnClickedButtonVcfAnimPlay`](../../symbols/97.md#sym-973624eb49f2ff3dac9ef931507aa20e514a6eab)
- [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L464-L470) `void CPageVCF::OnBnClickedButtonVcfAnimStop()` → [`OnBnClickedButtonVcfAnimStop`](../../symbols/79.md#sym-79149757ca37733dd07d26a5e8cdac10726c7403)
- [L472–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L472-L526) `void CPageVCF::OnBnClickedButtonVcfAnimAddcfg()` → [`OnBnClickedButtonVcfAnimAddcfg`](../../symbols/02.md#sym-02c4eeaf2a03508d0e05c75a2ae0e75fe747427b)
- [L528–547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L528-L547) `void CPageVCF::OnBnClickedButtonVcfAnimDelete()` → [`OnBnClickedButtonVcfAnimDelete`](../../symbols/94.md#sym-94972e6f10edeb7a8d28384978b20c354a227a83)
- [L549–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L549-L574) `void CPageVCF::OnBnClickedButtonVcfAnimClear()` → [`OnBnClickedButtonVcfAnimClear`](../../symbols/bf.md#sym-bfc0850ccc0ccfe193a72185c36fbbdce87e55eb)
- [L576–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L576-L590) `void CPageVCF::OnNMDblclkListVcfAnim(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListVcfAnim`](../../symbols/22.md#sym-2205dfa38c4e11fc2dae760252109cb7eceba58b)
- [L592–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L592-L606) `void CPageVCF::OnBnClickedVcfButtonBone1()` → [`OnBnClickedVcfButtonBone1`](../../symbols/09.md#sym-09174e495ef288e674a327965916c1d2db521657)
- [L608–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L608-L624) `void CPageVCF::OnBnClickedVcfButtonEditmat1()` → [`OnBnClickedVcfButtonEditmat1`](../../symbols/19.md#sym-19221ca926c60e13862e816adfbf1127645924cd)
- [L626–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L626-L632) `void CPageVCF::OnBnClickedVcfButtonResetMat1()` → [`OnBnClickedVcfButtonResetMat1`](../../symbols/97.md#sym-97ecc97981defa3eeffb866e07000ddedf206bc6)
- [L634–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L634-L648) `void CPageVCF::OnBnClickedVcfButtonBone2()` → [`OnBnClickedVcfButtonBone2`](../../symbols/45.md#sym-45e40ec48f306799b324eeff9c642c6e78dca207)
- [L650–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L650-L666) `void CPageVCF::OnBnClickedVcfButtonEditmat2()` → [`OnBnClickedVcfButtonEditmat2`](../../symbols/39.md#sym-39f807e1ecbf214cafe2cb12ca7d4016b6040b57)
- [L668–674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L668-L674) `void CPageVCF::OnBnClickedVcfButtonResetMat2()` → [`OnBnClickedVcfButtonResetMat2`](../../symbols/15.md#sym-15028ea973f64067d6742e381924d2f7f676f7fa)
- [L676–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L676-L684) `void CPageVCF::OnBnClickedButtonVcfTestSkin()` → [`OnBnClickedButtonVcfTestSkin`](../../symbols/79.md#sym-795f7b810476305e83906eea1aec2734de77a722)
- [L686–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L686-L696) `void CPageVCF::OnBnClickedButtonVcfTestSkinP()` → [`OnBnClickedButtonVcfTestSkinP`](../../symbols/21.md#sym-21e13256629e74110f358995192766723b5144c5)
- [L698–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L698-L707) `void CPageVCF::OnBnClickedButtonVcfTestSkinS()` → [`OnBnClickedButtonVcfTestSkinS`](../../symbols/98.md#sym-980a3254428501bc3f10c22bf960712a5ee49f71)
- [L709–754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L709-L754) `void CPageVCF::OnBnClickedButtonAniInsertVcf()` → [`OnBnClickedButtonAniInsertVcf`](../../symbols/08.md#sym-0805b5571f7f8adb7ec4f34ea866b832646bbb52)
- [L756–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L756-L761) `void CPageVCF::OnBnClickedVcfButtonManualMat1()` → [`OnBnClickedVcfButtonManualMat1`](../../symbols/30.md#sym-3011ee40ad76afac49e45fb566e7f66fc02f2f34)
- [L763–768](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L763-L768) `void CPageVCF::OnBnClickedVcfButtonManualMat2()` → [`OnBnClickedVcfButtonManualMat2`](../../symbols/5a.md#sym-5aabd0f4c73c41303d44d350fd28720ff407fce6)
- [L770–773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L770-L773) `void CPageVCF::OnBnClickedVcfButtonCancelMat1()` → [`OnBnClickedVcfButtonCancelMat1`](../../symbols/b2.md#sym-b21b5f6f950f22ba8f6ae27ed12cae0862b075cf)
- [L775–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L775-L778) `void CPageVCF::OnBnClickedVcfButtonCancelMat2()` → [`OnBnClickedVcfButtonCancelMat2`](../../symbols/bc.md#sym-bc37f8118cca2ea8abf85130bd41722765f14bc9)
- [L780–783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L780-L783) `void CPageVCF::OnBnClickedVcfButtonTestMat1()` → [`OnBnClickedVcfButtonTestMat1`](../../symbols/90.md#sym-909fc3cc79459f0e7445d75787b603a851d68a12)
- [L785–788](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L785-L788) `void CPageVCF::OnBnClickedVcfButtonTestMat2()` → [`OnBnClickedVcfButtonTestMat2`](../../symbols/4e.md#sym-4e369c182d4b1adcdc0a0a6c1b7496e2d528b29e)
- [L790–794](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L790-L794) `void CPageVCF::OnBnClickedVcfButtonSaveMat1()` → [`OnBnClickedVcfButtonSaveMat1`](../../symbols/e0.md#sym-e07e3f2adb05377f61e07b19abd0e257344d2edb)
- [L796–800](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L796-L800) `void CPageVCF::OnBnClickedVcfButtonSaveMat2()` → [`OnBnClickedVcfButtonSaveMat2`](../../symbols/c8.md#sym-c8964ab2ed5740153706de5b87caac929cb09804)
- [L802–824](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L802-L824) `void CPageVCF::ManualMatrixReset1()` → [`ManualMatrixReset1`](../../symbols/47.md#sym-47188c1c37ce16bd79aec2e551b926ea9edc2b01)
- [L826–848](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L826-L848) `void CPageVCF::ManualMatrixReset2()` → [`ManualMatrixReset2`](../../symbols/eb.md#sym-eb7ecb93047f7a46d1a15eeee81bea1763582910)
- [L850–871](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L850-L871) `void CPageVCF::ManualMatrixShow1()` → [`ManualMatrixShow1`](../../symbols/81.md#sym-811849cbf01c8f4cee16320cc7369d325c9fe5fe)
- [L873–894](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L873-L894) `void CPageVCF::ManualMatrixShow2()` → [`ManualMatrixShow2`](../../symbols/d8.md#sym-d842aa7429346b7414dcb7541e4803ef49159825)
- [L896–906](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L896-L906) `void CPageVCF::ManualMatrixSave1()` → [`ManualMatrixSave1`](../../symbols/55.md#sym-553e48fdd124a95ac0d7904389434e1ab5f9c931)
- [L908–918](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L908-L918) `void CPageVCF::ManualMatrixSave2()` → [`ManualMatrixSave2`](../../symbols/e3.md#sym-e3ff14ee15a9aeb2c4e850a52d3c7a76c0b18174)


### CPageVCF::CPageVCF — [L18–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L18-L27)

`CPageVCF::CPageVCF(LOGFONT logfont) : CPropertyPage(CPageVCF::IDD) , m_pFont( NULL ) , m_pSkin( NULL ) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L24) **assignment_expression** `m_bDlgInit = FALSE`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L25) **assignment_expression** `m_pFont = new CFont()`
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L25) **new_expression** `new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L26) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`


### CPageVCF::~CPageVCF — [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L29-L32)

`CPageVCF::~CPageVCF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L31) **call_expression** `SAFE_DELETE( m_pFont )`


### CPageVCF::DoDataExchange — [L34–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L34-L39)

`void CPageVCF::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L36) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L37) **call_expression** `DDX_Control(pDX, IDC_LIST_VCF_ANIM, m_List_Anim )`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L38) **call_expression** `DDX_Control(pDX, IDC_LIST_VCF_PIECE, m_List_Piece )`


### CPageVCF::OnInitDialog — [L78–99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L78-L99)

`BOOL CPageVCF::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L80) **call_expression** `CPropertyPage::OnInitDialog()`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L81) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L82) **assignment_expression** `m_bDlgInit = TRUE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L85) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L85) **binary_expression** `m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L85) **call_expression** `m_List_Anim.GetExtendedStyle()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L85) **call_expression** `m_List_Anim.SetExtendedStyle ( m_List_Anim.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L86) **call_expression** `m_List_Anim.GetClientRect ( &rectCtrl )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L87) **binary_expression** `( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L87) **binary_expression** `15* ( rectCtrl.right - rectCtrl.left )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L87) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L87) **call_expression** `m_List_Anim.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 15* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L88) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L88) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L88) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L88) **call_expression** `m_List_Anim.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L89) **binary_expression** `( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L89) **binary_expression** `25* ( rectCtrl.right - rectCtrl.left )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L89) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L89) **call_expression** `m_List_Anim.InsertColumn( 2, "<string>", LVCFMT_LEFT, ( 25* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L91) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L91) **binary_expression** `m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L91) **call_expression** `m_List_Piece.GetExtendedStyle()`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L91) **call_expression** `m_List_Piece.SetExtendedStyle ( m_List_Piece.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L92) **call_expression** `m_List_Piece.GetClientRect ( &rectCtrl )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L93) **binary_expression** `( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L93) **binary_expression** `40* ( rectCtrl.right - rectCtrl.left )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L93) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L93) **call_expression** `m_List_Piece.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 40* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L94) **binary_expression** `( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L94) **binary_expression** `60* ( rectCtrl.right - rectCtrl.left )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L94) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L94) **call_expression** `m_List_Piece.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 60* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L96) **call_expression** `ResetTool()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L98) **return_statement** `return TRUE;`


### CPageVCF::ResetTool — [L101–156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L101-L156)

`void CPageVCF::ResetTool()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L103) **assignment_expression** `m_pSkin = NULL`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L104) **assignment_expression** `m_pData = NULL`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L106) **call_expression** `SetWin_Text( this, IDC_EDIT_VCF_FILENAME, "<string>" )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L107) **call_expression** `SetWin_Text( this, IDC_EDIT_VCF_SKELETON, "<string>" )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L108) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_SCALE, 1.0f )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L109) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_HEIGHT, 1.0f )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L110) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_RADIUS, 1.0f )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L111) **call_expression** `SetWin_Check( this, IDC_CHECK_VCF_WORLDOBJECT, FALSE )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L113) **call_expression** `SetWin_Text( this, IDC_VCF_EDIT_BONE_1, "<string>" )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L114) **call_expression** `SetWin_Text( this, IDC_VCF_EDIT_BONE_2, "<string>" )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L116) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L117) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L119) **call_expression** `SetWin_Text( this, IDC_EDIT_ANI_INSERT_VCF, "<string>" )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L121) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_VCF_1, 0.0f )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L122) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_VCF_1, 0.0f )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L123) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_VCF_1, 0.0f )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L124) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_VCF_1, 0.0f )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L125) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_VCF_1, 0.0f )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L126) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_VCF_1, 0.0f )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L128) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_X_VCF_2, 0.0f )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L129) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Y_VCF_2, 0.0f )`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L130) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_TRANS_Z_VCF_2, 0.0f )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L131) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_X_VCF_2, 0.0f )`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L132) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Y_VCF_2, 0.0f )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L133) **call_expression** `SetWin_Num_float( this, IDC_EDIT_MATRIX_ROTATE_Z_VCF_2, 0.0f )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L135) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_VCF_1, FALSE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L136) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_VCF_1, FALSE )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L137) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_VCF_1, FALSE )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L138) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_VCF_1, FALSE )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L139) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_VCF_1, FALSE )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L140) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_VCF_1, FALSE )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L142) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_X_VCF_2, FALSE )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L143) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Y_VCF_2, FALSE )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L144) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_TRANS_Z_VCF_2, FALSE )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L145) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_X_VCF_2, FALSE )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L146) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Y_VCF_2, FALSE )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L147) **call_expression** `SetWin_Enable( this, IDC_EDIT_MATRIX_ROTATE_Z_VCF_2, FALSE )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L149) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_TEST_MAT_1, FALSE )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L150) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_SAVE_MAT_1, FALSE )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L151) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_CANCEL_MAT_1, FALSE )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L153) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_TEST_MAT_2, FALSE )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L154) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_SAVE_MAT_2, FALSE )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L155) **call_expression** `SetWin_Enable( this, IDC_VCF_BUTTON_CANCEL_MAT_2, FALSE )`


### CPageVCF::OnBnClickedButtonVcfNew — [L158–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L158-L167)

`void CPageVCF::OnBnClickedButtonVcfNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L160) **call_expression** `CEditorSkinCharView::GetView()`
- [L160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L160) **call_expression** `CEditorSkinCharView::GetView()->VCFNew()`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L162) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pVehicle`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L162) **call_expression** `CEditorSkinCharView::GetView()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L163) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pVehicleData`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L163) **call_expression** `CEditorSkinCharView::GetView()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L165) **binary_expression** `m_pSkin && m_pData`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L165) **if_statement** `if ( m_pSkin && m_pData )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L166) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedButtonVcfLoad — [L169–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L169-L185)

`void CPageVCF::OnBnClickedButtonVcfLoad()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L171) **init_declarator** `szFilter = "<string>"`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L172) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L172) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L173) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxVehicleDataContainer::GetInstance().GetPath()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L173) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L173) **call_expression** `DxVehicleDataContainer::GetInstance().GetPath()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L174) **binary_expression** `dlg.DoModal() != IDOK`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L174) **call_expression** `dlg.DoModal()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L174) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L174) **return_statement** `return;`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L176) **call_expression** `CEditorSkinCharView::GetView()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L176) **call_expression** `CEditorSkinCharView::GetView()->VCFLoad( dlg.GetFileName().GetString() )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L176) **call_expression** `dlg.GetFileName()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L176) **call_expression** `dlg.GetFileName().GetString()`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L176) **init_declarator** `bOK = CEditorSkinCharView::GetView()->VCFLoad( dlg.GetFileName().GetString() )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L177) **if_statement** `if ( bOK )`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L179) **assignment_expression** `m_pSkin = CEditorSkinCharView::GetView()->m_pVehicle`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L179) **call_expression** `CEditorSkinCharView::GetView()`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L180) **assignment_expression** `m_pData = CEditorSkinCharView::GetView()->m_pVehicleData`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L180) **call_expression** `CEditorSkinCharView::GetView()`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L182) **binary_expression** `m_pSkin && m_pData`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L182) **if_statement** `if ( m_pSkin && m_pData )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L183) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedButtonVcfSave — [L187–230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L187-L230)

`void CPageVCF::OnBnClickedButtonVcfSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L189) **if_statement** `if( !m_pData )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L189) **return_statement** `return;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L189) **unary_expression** `!m_pData`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L190) **if_statement** `if( !m_pSkin )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L190) **return_statement** `return;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L190) **unary_expression** `!m_pSkin`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L192) **call_expression** `m_pData->GetSkeleton()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L192) **if_statement** `if( !m_pData->GetSkeleton() )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L192) **unary_expression** `!m_pData->GetSkeleton()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L194) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L194) **call_expression** `GetSafeHwnd()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L195) **return_statement** `return;`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L198) **call_expression** `m_pData->GetAniList()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L198) **call_expression** `m_pData->GetAniList().size()`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L198) **if_statement** `if( !m_pData->GetAniList().size() )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L198) **unary_expression** `!m_pData->GetAniList().size()`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L200) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L200) **call_expression** `GetSafeHwnd()`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L201) **return_statement** `return;`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L204) **call_expression** `m_pData->m_strCharFront.empty()`
- [L204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L204) **if_statement** `if ( m_pData->m_strCharFront.empty() )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L206) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L206) **call_expression** `GetSafeHwnd()`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L207) **return_statement** `return;`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L210) **call_expression** `m_pData->m_strCharBack.empty()`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L210) **if_statement** `if ( m_pData->m_strCharBack.empty() )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L212) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L212) **call_expression** `GetSafeHwnd()`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L213) **return_statement** `return;`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L216) **assignment_expression** `m_pData->m_affCharFront = *m_pSkin->m_affCharFront.m_pAffineParts`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L217) **assignment_expression** `m_pData->m_affCharBack = *m_pSkin->m_affCharBack.m_pAffineParts`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L219) **init_declarator** `szFilter = "<string>"`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L220) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L220) **call_expression** `m_pData->GetFileName()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L220) **init_declarator** `dlg(FALSE,"<string>", m_pData->GetFileName(), OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L221) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxVehicleDataContainer::GetInstance().GetPath()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L221) **call_expression** `DxVehicleDataContainer::GetInstance()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L221) **call_expression** `DxVehicleDataContainer::GetInstance().GetPath()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L222) **binary_expression** `dlg.DoModal() != IDOK`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L222) **call_expression** `dlg.DoModal()`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L222) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L222](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L222) **return_statement** `return;`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L224) **call_expression** `CEditorSkinCharView::GetView()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L224) **call_expression** `CEditorSkinCharView::GetView()->VCFSave( dlg.GetFileName().GetString() )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L224) **call_expression** `dlg.GetFileName()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L224) **call_expression** `dlg.GetFileName().GetString()`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L224) **init_declarator** `bOK = CEditorSkinCharView::GetView()->VCFSave( dlg.GetFileName().GetString() )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L225) **if_statement** `if ( bOK )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L227) **binary_expression** `m_pSkin && m_pData`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L227) **if_statement** `if ( m_pSkin && m_pData )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L228) **call_expression** `DataShow()`


### CPageVCF::DataShow — [L232–253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L232-L253)

`void CPageVCF::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L234) **if_statement** `if ( !m_pData )`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L234) **return_statement** `return;`
- [L234](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L234) **unary_expression** `!m_pData`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L236) **call_expression** `SetWin_Text( this, IDC_EDIT_VCF_FILENAME, m_pData->GetFileName() )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L236) **call_expression** `m_pData->GetFileName()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L237) **call_expression** `SetWin_Text( this, IDC_EDIT_VCF_SKELETON, m_pData->GetSkeletonName() )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L237) **call_expression** `m_pData->GetSkeletonName()`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L238) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_SCALE, m_pData->m_fScale )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L239) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_HEIGHT, m_pData->m_fHeight )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L240) **call_expression** `SetWin_Num_float( this, IDC_EDIT_VCF_RADIUS, m_pData->m_fRadius )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L241) **call_expression** `SetWin_Check( this, IDC_CHECK_VCF_WORLDOBJECT, m_pData->m_bWorldObj )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L243) **call_expression** `SetWin_Text( this, IDC_VCF_EDIT_BONE_1, m_pData->m_strCharFront.c_str() )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L243) **call_expression** `m_pData->m_strCharFront.c_str()`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L244) **call_expression** `SetWin_Text( this, IDC_VCF_EDIT_BONE_2, m_pData->m_strCharBack.c_str() )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L244) **call_expression** `m_pData->m_strCharBack.c_str()`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L246) **call_expression** `DataShowAnim()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L247) **call_expression** `DataShowPiece()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L249) **call_expression** `CEditorSkinCharView::GetView()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L249) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( FALSE )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L251) **call_expression** `ManualMatrixReset1()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L252) **call_expression** `ManualMatrixReset2()`


### CPageVCF::DataShowAnim — [L255–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L255-L276)

`void CPageVCF::DataShowAnim()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L257) **call_expression** `m_List_Anim.DeleteAllItems()`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L259) **if_statement** `if ( !m_pData )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L259) **return_statement** `return;`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L259) **unary_expression** `!m_pData`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L261) **call_expression** `m_List_Anim.SetRedraw( FALSE )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L263) **call_expression** `m_pData->GetAniList ()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L263) **init_declarator** `vecAnim = m_pData->GetAniList ()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **binary_expression** `i<(int)vecAnim.size()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **call_expression** `vecAnim.size()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **cast_expression** `(int)vecAnim.size()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **for_statement** `for ( int i= 0; i<(int)vecAnim.size(); ++ i )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **init_declarator** `i= 0`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L264) **update_expression** `++ i`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L267) **call_expression** `sprintf( szTempChar, "<string>", i )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L268) **call_expression** `m_List_Anim.InsertItem( i, szTempChar )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L269) **call_expression** `m_List_Anim.SetItemText( i, 1, vecAnim[i]->pAnimCont->m_szName )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L271) **call_expression** `sprintf( szTempChar, "<string>", vecAnim[i]->pAnimCont->m_MainType, vecAnim[i]->pAnimCont->m_SubType )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L272) **call_expression** `m_List_Anim.SetItemText( i, 2, szTempChar )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L275) **call_expression** `m_List_Anim.SetRedraw( TRUE )`


### CPageVCF::DataShowPiece — [L278–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L278-L298)

`void CPageVCF::DataShowPiece()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L280) **call_expression** `m_List_Piece.DeleteAllItems()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L282) **if_statement** `if ( !m_pData )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L282) **return_statement** `return;`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L282) **unary_expression** `!m_pData`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L284) **call_expression** `m_List_Piece.SetRedraw( FALSE )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L286) **binary_expression** `i<PIECE_SIZE`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L286) **for_statement** `for ( int i= 0; i<PIECE_SIZE; ++ i )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L286) **init_declarator** `i= 0`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L286) **update_expression** `++ i`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L288) **call_expression** `m_List_Piece.InsertItem( i, SKINTYPE_STRING::m_szPIECETYPE[i] )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L290) **call_expression** `m_pData->GetPiece( i )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L290) **init_declarator** `pPIECE = m_pData->GetPiece( i )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L291) **if_statement** `if ( pPIECE )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L293) **call_expression** `m_List_Piece.SetItemText( i, 1, pPIECE->m_szFileName )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L297) **call_expression** `m_List_Piece.SetRedraw( TRUE )`


### CPageVCF::ResetAnimation — [L300–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L300-L313)

`void CPageVCF::ResetAnimation()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L302) **if_statement** `if ( !m_pSkin )`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L302) **return_statement** `return;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L302) **unary_expression** `!m_pSkin`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L303) **if_statement** `if ( !m_pData )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L303) **return_statement** `return;`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L303) **unary_expression** `!m_pData`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L305) **call_expression** `m_pSkin->ResetAnimationCore()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L306) **call_expression** `m_pData->ResetAnimationCore()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L308) **binary_expression** `m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L308) **call_expression** `m_pSkin->GetSkeleton()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L308) **if_statement** `if ( m_pSkin->GetSkeleton() && m_pSkin->GetSkeleton()->pBoneRoot )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L309) **call_expression** `m_pSkin->GetSkeleton()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L309) **call_expression** `m_pSkin->GetSkeleton()->pBoneRoot->ResetBone()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L311) **binary_expression** `m_pData->GetSkeleton() && m_pData->GetSkeleton()->pBoneRoot`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L311) **call_expression** `m_pData->GetSkeleton()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L311) **if_statement** `if ( m_pData->GetSkeleton() && m_pData->GetSkeleton()->pBoneRoot )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L312) **call_expression** `m_pData->GetSkeleton()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L312) **call_expression** `m_pData->GetSkeleton()->pBoneRoot->ResetBone()`


### CPageVCF::OnBnClickedButtonVcfSkeleton — [L315–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L315-L353)

`void CPageVCF::OnBnClickedButtonVcfSkeleton()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L317) **if_statement** `if ( !m_pSkin )`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L317) **return_statement** `return;`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L317) **unary_expression** `!m_pSkin`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L318) **if_statement** `if ( !m_pData )`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L318) **return_statement** `return;`
- [L318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L318) **unary_expression** `!m_pData`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L320) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L320) **call_expression** `GetSafeHwnd()`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L320) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L321) **binary_expression** `nRETURN != IDYES`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L321) **if_statement** `if ( nRETURN != IDYES )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L321) **return_statement** `return;`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L323) **init_declarator** `szFilterInput = "<string>"`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L324) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L324) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput, this )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L325) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxBoneCollector::GetInstance().GetPath()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L325) **call_expression** `DxBoneCollector::GetInstance()`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L325) **call_expression** `DxBoneCollector::GetInstance().GetPath()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L326) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L326) **call_expression** `dlgInput.DoModal()`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L326) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L326) **return_statement** `return;`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L328) **call_expression** `dlgInput.GetFileName()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L328) **init_declarator** `strSkeleton = dlgInput.GetFileName()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **call_expression** `CEditorSkinCharView::GetView()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **call_expression** `DxBoneCollector::GetInstance()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **call_expression** `DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **call_expression** `strSkeleton.c_str()`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L329) **init_declarator** `* pSkeleton = DxBoneCollector::GetInstance().Load( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L330) **if_statement** `if ( pSkeleton )`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L332) **call_expression** `ResetAnimation()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L334) **call_expression** `m_pData->ClearAll()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L335) **call_expression** `m_pSkin->ClearAll()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L337) **call_expression** `CEditorSkinCharView::GetView()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L337) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L337) **call_expression** `m_pData->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L337) **call_expression** `strSkeleton.c_str()`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L337) **init_declarator** `bOK = m_pData->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L338) **if_statement** `if ( !bOK )`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L338) **unary_expression** `!bOK`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L340) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strSkeleton.c_str() )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L340) **call_expression** `GetSafeHwnd()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L340) **call_expression** `strSkeleton.c_str()`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L341) **return_statement** `return;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L344) **assignment_expression** `bOK = m_pSkin->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L344) **call_expression** `CEditorSkinCharView::GetView()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L344) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L344) **call_expression** `m_pSkin->LoadSkeleton( strSkeleton.c_str(), CEditorSkinCharView::GetView()->Get3DDevice() )`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L344) **call_expression** `strSkeleton.c_str()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L345) **if_statement** `if ( !bOK )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L345) **unary_expression** `!bOK`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L347) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strSkeleton.c_str() )`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L347) **call_expression** `GetSafeHwnd()`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L347) **call_expression** `strSkeleton.c_str()`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L348) **return_statement** `return;`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L351) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedButtonVcfApply — [L355–369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L355-L369)

`void CPageVCF::OnBnClickedButtonVcfApply()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L357) **if_statement** `if ( !m_pSkin )`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L357) **return_statement** `return;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L357) **unary_expression** `!m_pSkin`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L358) **if_statement** `if ( !m_pData )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L358) **return_statement** `return;`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L358) **unary_expression** `!m_pData`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L360) **assignment_expression** `m_pData->m_fScale = GetWin_Num_float( this, IDC_EDIT_VCF_SCALE )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L360) **call_expression** `GetWin_Num_float( this, IDC_EDIT_VCF_SCALE )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L361) **assignment_expression** `m_pData->m_fHeight = GetWin_Num_float( this, IDC_EDIT_VCF_HEIGHT )`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L361) **call_expression** `GetWin_Num_float( this, IDC_EDIT_VCF_HEIGHT )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L362) **assignment_expression** `m_pData->m_fRadius = GetWin_Num_float( this, IDC_EDIT_VCF_RADIUS )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L362) **call_expression** `GetWin_Num_float( this, IDC_EDIT_VCF_RADIUS )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L363) **assignment_expression** `m_pData->m_bWorldObj = GetWin_Check( this, IDC_CHECK_VCF_WORLDOBJECT )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L363) **call_expression** `GetWin_Check( this, IDC_CHECK_VCF_WORLDOBJECT )`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L364) **call_expression** `m_pData->SetRadiusHeight()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L366) **call_expression** `m_pSkin->SetScale( m_pData->m_fScale )`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L367) **call_expression** `m_pSkin->SetRadiusHeight( m_pData )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L368) **call_expression** `m_pSkin->SetWorldObj( m_pData->m_bWorldObj )`


### CPageVCF::OnBnClickedButtonVcfPieceCps — [L371–436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L371-L436)

`void CPageVCF::OnBnClickedButtonVcfPieceCps()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L373) **if_statement** `if ( !m_pSkin )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L373) **return_statement** `return;`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L373) **unary_expression** `!m_pSkin`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L374) **if_statement** `if ( !m_pData )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L374) **return_statement** `return;`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L374) **unary_expression** `!m_pData`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L376) **init_declarator** `szFilterInput = "<string>"`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L377) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L377) **init_declarator** `dlgInput(true,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput,this)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L378) **assignment_expression** `dlgInput.m_ofn.lpstrInitialDir = DxSkinPieceContainer::GetInstance().GetPath()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L378) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L378) **call_expression** `DxSkinPieceContainer::GetInstance().GetPath()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L379) **binary_expression** `dlgInput.DoModal() != IDOK`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L379) **call_expression** `dlgInput.DoModal()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L379) **if_statement** `if ( dlgInput.DoModal() != IDOK )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L379) **return_statement** `return;`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L381) **call_expression** `dlgInput.GetFileName()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L381) **init_declarator** `strFILE = dlgInput.GetFileName()`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L382) **init_declarator** `pPiece = new DxSkinPiece`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L382) **new_expression** `new DxSkinPiece`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L383) **call_expression** `CEditorSkinCharView::GetView()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L383) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L383) **call_expression** `pPiece->LoadPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L383) **call_expression** `strFILE.c_str()`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L383) **init_declarator** `hr = pPiece->LoadPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L384) **call_expression** `FAILED(hr)`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L384) **if_statement** `if ( FAILED(hr) )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L386) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L386) **call_expression** `GetSafeHwnd()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L386) **call_expression** `strFILE.c_str()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L387) **call_expression** `SAFE_DELETE( pPiece )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L388) **return_statement** `return;`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L392) **call_expression** `m_pData->GetSkeletonName()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L392) **init_declarator** `strFile1( m_pData->GetSkeletonName() )`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L393) **call_expression** `strFile1.MakeLower()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L395) **init_declarator** `strFile2( pPiece->m_szSkeleton )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L396) **call_expression** `strFile2.MakeLower()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L398) **binary_expression** `_tcscmp(strFile1.GetString(),strFile2.GetString()) != 0`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L398) **call_expression** `_tcscmp(strFile1.GetString(),strFile2.GetString())`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L398) **call_expression** `strFile1.GetString()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L398) **call_expression** `strFile2.GetString()`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L398) **if_statement** `if( _tcscmp(strFile1.GetString(),strFile2.GetString()) != 0 )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L400) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L400) **call_expression** `GetSafeHwnd()`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L400) **call_expression** `strFILE.c_str()`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L401) **call_expression** `SAFE_DELETE( pPiece )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L402) **return_statement** `return;`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L405) **call_expression** `m_pSkin->ResetPiece( pPiece->m_emType )`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L406) **call_expression** `CEditorSkinCharView::GetView()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L406) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L406) **call_expression** `m_pData->ResetPiece( CEditorSkinCharView::GetView()->Get3DDevice(), pPiece->m_emType )`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L408) **call_expression** `SAFE_DELETE( pPiece )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L409) **call_expression** `DxSkinPieceContainer::GetInstance()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L409) **call_expression** `DxSkinPieceContainer::GetInstance().DeletePiece ( strFILE.c_str() )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L409) **call_expression** `strFILE.c_str()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L411) **assignment_expression** `hr = m_pData->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L411) **call_expression** `CEditorSkinCharView::GetView()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L411) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L411) **call_expression** `m_pData->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), TRUE )`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L411) **call_expression** `strFILE.c_str()`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L412) **call_expression** `FAILED(hr)`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L412) **if_statement** `if ( FAILED(hr) )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L414) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L414) **call_expression** `GetSafeHwnd()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L414) **call_expression** `strFILE.c_str()`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L415) **return_statement** `return;`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L418) **assignment_expression** `hr = m_pSkin->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L418) **call_expression** `CEditorSkinCharView::GetView()`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L418) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L418) **call_expression** `m_pSkin->SetPiece( strFILE.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), 0, 0, TRUE )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L418) **call_expression** `strFILE.c_str()`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L419) **call_expression** `FAILED(hr)`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L419) **if_statement** `if ( FAILED(hr) )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L421) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFILE.c_str() )`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L421) **call_expression** `GetSafeHwnd()`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L421) **call_expression** `strFILE.c_str()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L422) **return_statement** `return;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L425) **call_expression** `DataShowPiece()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L427) **binary_expression** `nItem < m_List_Piece.GetItemCount()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L427) **call_expression** `m_List_Piece.GetItemCount()`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L427) **for_statement** `for( int nItem = 0; nItem < m_List_Piece.GetItemCount(); nItem++)`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L427) **init_declarator** `nItem = 0`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L427) **update_expression** `nItem++`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L429) **call_expression** `m_List_Piece.GetItemText( nItem, 1 )`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L429) **init_declarator** `str = m_List_Piece.GetItemText( nItem, 1 )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L430) **binary_expression** `_tcscmp( strFILE.c_str(), str.c_str() ) == 0`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L430) **call_expression** `_tcscmp( strFILE.c_str(), str.c_str() )`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L430) **call_expression** `str.c_str()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L430) **call_expression** `strFILE.c_str()`
- [L430](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L430) **if_statement** `if( _tcscmp( strFILE.c_str(), str.c_str() ) == 0 )`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L432) **call_expression** `m_List_Piece.EnsureVisible( nItem, TRUE )`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L433) **call_expression** `m_List_Piece.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageVCF::OnBnClickedButtonVcfPieceReset — [L438–450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L438-L450)

`void CPageVCF::OnBnClickedButtonVcfPieceReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L440) **if_statement** `if ( !m_pSkin )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L440) **return_statement** `return;`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L440) **unary_expression** `!m_pSkin`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L441) **if_statement** `if ( !m_pData )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L441) **return_statement** `return;`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L441) **unary_expression** `!m_pData`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L443) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L443) **call_expression** `m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L443) **init_declarator** `nSelect = m_List_Piece.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L444) **binary_expression** `nSelect == -1`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L444) **if_statement** `if( nSelect == -1 )`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L444) **return_statement** `return;`
- [L446](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L446) **call_expression** `m_pSkin->ResetPiece( nSelect )`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L447) **call_expression** `CEditorSkinCharView::GetView()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L447) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L447](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L447) **call_expression** `m_pData->ResetPiece( CEditorSkinCharView::GetView()->Get3DDevice(), nSelect )`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L449) **call_expression** `DataShowPiece()`


### CPageVCF::OnBnClickedButtonVcfAnimPlay — [L452–462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L452-L462)

`void CPageVCF::OnBnClickedButtonVcfAnimPlay()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L454) **if_statement** `if ( !m_pSkin )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L454) **return_statement** `return;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L454) **unary_expression** `!m_pSkin`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L455) **if_statement** `if ( !m_pData )`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L455) **return_statement** `return;`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L455) **unary_expression** `!m_pData`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L457) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L457) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L457) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L458) **binary_expression** `nSelect == -1`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L458) **if_statement** `if( nSelect == -1 )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L458) **return_statement** `return;`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L459) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L459) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L460) **call_expression** `m_pSkin->SELECTANI( str.c_str() )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L460) **call_expression** `str.c_str()`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L461) **call_expression** `m_pData->SELECTANI( str.c_str() )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L461) **call_expression** `str.c_str()`


### CPageVCF::OnBnClickedButtonVcfAnimStop — [L464–470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L464-L470)

`void CPageVCF::OnBnClickedButtonVcfAnimStop()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L466) **if_statement** `if ( !m_pSkin )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L466) **return_statement** `return;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L466) **unary_expression** `!m_pSkin`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L467) **if_statement** `if ( !m_pData )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L467) **return_statement** `return;`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L467) **unary_expression** `!m_pData`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L469) **call_expression** `ResetAnimation()`


### CPageVCF::OnBnClickedButtonVcfAnimAddcfg — [L472–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L472-L526)

`void CPageVCF::OnBnClickedButtonVcfAnimAddcfg()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L474) **if_statement** `if ( !m_pSkin )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L474) **return_statement** `return;`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L474) **unary_expression** `!m_pSkin`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L475) **if_statement** `if ( !m_pData )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L475) **return_statement** `return;`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L475) **unary_expression** `!m_pData`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L477) **call_expression** `m_pData->GetSkeleton()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L477) **if_statement** `if ( !m_pData->GetSkeleton() )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L477) **unary_expression** `!m_pData->GetSkeleton()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L479) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L479) **call_expression** `GetSafeHwnd()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L480) **return_statement** `return;`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L483) **init_declarator** `szFilterInput = "<string>"`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L484) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L484](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L484) **init_declarator** `dlg( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilterInput, this )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L485) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinAniMan::GetInstance().GetPath()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L485) **call_expression** `DxSkinAniMan::GetInstance()`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L485) **call_expression** `DxSkinAniMan::GetInstance().GetPath()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L486) **binary_expression** `dlg.DoModal() != IDOK`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L486) **call_expression** `dlg.DoModal()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L486) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L486) **return_statement** `return;`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L488) **call_expression** `dlg.GetFileName()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L488) **call_expression** `dlg.GetFileName().GetString()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L488) **init_declarator** `strFile = dlg.GetFileName().GetString()`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L489) **call_expression** `strFile.ReverseFind ( "<string>" )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L489) **init_declarator** `nIndex = strFile.ReverseFind ( "<string>" )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L490) **binary_expression** `strFile.Left(nIndex) + "<string>"`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L490) **call_expression** `strFile.Left(nIndex)`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L490) **init_declarator** `strFileName = strFile.Left(nIndex) + "<string>"`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `CEditorSkinCharView::GetView()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `DxSkinAniMan::GetInstance()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `m_pData->GetSkeletonName()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **call_expression** `strFileName.c_str()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L492) **init_declarator** `pAnim = DxSkinAniMan::GetInstance().LoadAnimContainer ( strFileName.c_str(), m_pData->GetSkeletonName(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L493) **if_statement** `if ( !pAnim )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L493) **unary_expression** `!pAnim`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L495) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L495) **call_expression** `GetSafeHwnd()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L495) **call_expression** `strFileName.c_str()`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L496) **return_statement** `return;`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L499) **call_expression** `ResetAnimation()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L501) **call_expression** `CEditorSkinCharView::GetView()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L501) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L501) **call_expression** `m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L501) **call_expression** `strFileName.c_str()`
- [L501](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L501) **init_declarator** `bOK = m_pSkin->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L502) **if_statement** `if ( !bOK )`
- [L502](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L502) **unary_expression** `!bOK`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L504) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L504) **call_expression** `GetSafeHwnd()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L504) **call_expression** `strFileName.c_str()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L505) **return_statement** `return;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L508) **assignment_expression** `bOK = m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L508) **call_expression** `CEditorSkinCharView::GetView()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L508) **call_expression** `CEditorSkinCharView::GetView()->Get3DDevice()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L508) **call_expression** `m_pData->LoadAnimation( strFileName.c_str(), CEditorSkinCharView::GetView()->Get3DDevice(), FALSE )`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L508) **call_expression** `strFileName.c_str()`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L509) **if_statement** `if ( !bOK )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L509) **unary_expression** `!bOK`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L511) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", strFileName.c_str() )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L511) **call_expression** `GetSafeHwnd()`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L511) **call_expression** `strFileName.c_str()`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L512) **return_statement** `return;`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L515) **call_expression** `DataShowAnim()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L517) **binary_expression** `nItem < m_List_Anim.GetItemCount()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L517) **call_expression** `m_List_Anim.GetItemCount()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L517) **for_statement** `for( int nItem = 0; nItem < m_List_Anim.GetItemCount(); nItem++)`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L517) **init_declarator** `nItem = 0`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L517) **update_expression** `nItem++`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L519) **call_expression** `m_List_Anim.GetItemText( nItem, 1 )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L519) **init_declarator** `str = m_List_Anim.GetItemText( nItem, 1 )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L520) **binary_expression** `_tcscmp( strFileName.c_str(), str.c_str() ) == 0`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L520) **call_expression** `_tcscmp( strFileName.c_str(), str.c_str() )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L520) **call_expression** `str.c_str()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L520) **call_expression** `strFileName.c_str()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L520) **if_statement** `if( _tcscmp( strFileName.c_str(), str.c_str() ) == 0 )`
- [L522](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L522) **call_expression** `m_List_Anim.EnsureVisible( nItem, TRUE )`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L523) **call_expression** `m_List_Anim.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`


### CPageVCF::OnBnClickedButtonVcfAnimDelete — [L528–547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L528-L547)

`void CPageVCF::OnBnClickedButtonVcfAnimDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L530) **if_statement** `if ( !m_pSkin )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L530) **return_statement** `return;`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L530) **unary_expression** `!m_pSkin`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L531) **if_statement** `if ( !m_pData )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L531) **return_statement** `return;`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L531) **unary_expression** `!m_pData`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L533) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L533) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L533) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L534) **binary_expression** `nSelect == -1`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L534) **if_statement** `if( nSelect == -1 )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L534) **return_statement** `return;`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L535) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L535) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L537) **call_expression** `ResetAnimation()`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L539) **call_expression** `m_pSkin->ReleaseAnimation( str.c_str() )`
- [L539](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L539) **call_expression** `str.c_str()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L540) **call_expression** `m_pData->ReleaseAnimation( str.c_str() )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L540) **call_expression** `str.c_str()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L542) **call_expression** `DataShowAnim()`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L544) **binary_expression** `nSelect > 1`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L544) **binary_expression** `nSelect-1`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L544) **conditional_expression** `nSelect > 1? nSelect-1:nSelect`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L544) **init_declarator** `nNewSelect = nSelect > 1? nSelect-1:nSelect`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L545) **call_expression** `m_List_Anim.EnsureVisible( nNewSelect, TRUE )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L546) **call_expression** `m_List_Anim.SetItemState( nNewSelect, LVIS_SELECTED, LVIS_SELECTED )`


### CPageVCF::OnBnClickedButtonVcfAnimClear — [L549–574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L549-L574)

`void CPageVCF::OnBnClickedButtonVcfAnimClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L551) **if_statement** `if ( !m_pSkin )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L551) **return_statement** `return;`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L551) **unary_expression** `!m_pSkin`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L552) **if_statement** `if ( !m_pData )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L552) **return_statement** `return;`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L552) **unary_expression** `!m_pData`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L554) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L554) **call_expression** `GetSafeHwnd()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L554) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L555) **binary_expression** `nRETURN != IDYES`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L555) **if_statement** `if ( nRETURN != IDYES )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L555) **return_statement** `return;`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L557) **call_expression** `ResetAnimation()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L559) **call_expression** `m_pSkin->GetAniList()`
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L559) **init_declarator** `vecNode = m_pSkin->GetAniList()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L560) **binary_expression** `i<vecNode.size()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L560) **call_expression** `vecNode.size()`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L560) **for_statement** `for( size_t i=0; i<vecNode.size(); ++i )`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L560) **init_declarator** `i=0`
- [L560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L560) **update_expression** `++i`
- [L562](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L562) **init_declarator** `strAniName = vecNode[i]->pAnimCont->m_szName`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L563) **call_expression** `m_pSkin->ReleaseAnimation( strAniName.c_str() )`
- [L563](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L563) **call_expression** `strAniName.c_str()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L566) **assignment_expression** `vecNode = m_pData->GetAniList()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L566) **call_expression** `m_pData->GetAniList()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L567) **binary_expression** `i<vecNode.size()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L567) **call_expression** `vecNode.size()`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L567) **for_statement** `for( size_t i=0; i<vecNode.size(); ++i )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L567) **init_declarator** `i=0`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L567) **update_expression** `++i`
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L569) **init_declarator** `strAniName = vecNode[i]->pAnimCont->m_szName`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L570) **call_expression** `m_pData->ReleaseAnimation( strAniName.c_str() )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L570) **call_expression** `strAniName.c_str()`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L573) **call_expression** `DataShowAnim()`


### CPageVCF::OnNMDblclkListVcfAnim — [L576–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L576-L590)

`void CPageVCF::OnNMDblclkListVcfAnim(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L578) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L578) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L580) **assignment_expression** `*pResult = 0`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L582) **if_statement** `if ( !m_pSkin )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L582) **return_statement** `return;`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L582) **unary_expression** `!m_pSkin`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L583) **if_statement** `if ( !m_pData )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L583) **return_statement** `return;`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L583) **unary_expression** `!m_pData`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L585) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L585) **call_expression** `m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L585) **init_declarator** `nSelect = m_List_Anim.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L586) **binary_expression** `nSelect == -1`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L586) **if_statement** `if( nSelect == -1 )`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L586) **return_statement** `return;`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L587) **call_expression** `m_List_Anim.GetItemText( nSelect, 1 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L587) **init_declarator** `str = m_List_Anim.GetItemText( nSelect, 1 )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L588) **call_expression** `m_pSkin->SELECTANI( str.c_str() )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L588) **call_expression** `str.c_str()`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L589) **call_expression** `m_pData->SELECTANI( str.c_str() )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L589) **call_expression** `str.c_str()`


### CPageVCF::OnBnClickedVcfButtonBone1 — [L592–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L592-L606)

`void CPageVCF::OnBnClickedVcfButtonBone1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L594) **if_statement** `if ( !m_pSkin )`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L594) **return_statement** `return;`
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L594) **unary_expression** `!m_pSkin`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L595) **if_statement** `if ( !m_pData )`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L595) **return_statement** `return;`
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L595) **unary_expression** `!m_pData`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L597) **call_expression** `g_strPICK_BONE.size()`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L597) **if_statement** `if ( !g_strPICK_BONE.size() )`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L597) **return_statement** `return;`
- [L597](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L597) **unary_expression** `!g_strPICK_BONE.size()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L599) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L599) **call_expression** `GetSafeHwnd()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L599) **call_expression** `g_strPICK_BONE.c_str()`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L599) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L600) **binary_expression** `nRETURN != IDYES`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L600) **if_statement** `if ( nRETURN != IDYES )`
- [L600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L600) **return_statement** `return;`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L602) **assignment_expression** `m_pSkin->m_strCharFront = g_strPICK_BONE.c_str()`
- [L602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L602) **call_expression** `g_strPICK_BONE.c_str()`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L603) **assignment_expression** `m_pData->m_strCharFront = g_strPICK_BONE.c_str()`
- [L603](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L603) **call_expression** `g_strPICK_BONE.c_str()`
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L605) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedVcfButtonEditmat1 — [L608–624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L608-L624)

`void CPageVCF::OnBnClickedVcfButtonEditmat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L610) **if_statement** `if( !m_pSkin )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L610) **return_statement** `return;`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L610) **unary_expression** `!m_pSkin`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L612) **call_expression** `CEditorSkinCharView::GetView()`
- [L612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L612) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( TRUE )`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L613) **call_expression** `CEditorSkinCharView::GetView()`
- [L613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L613) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetAffineMatrix( &m_pSkin->m_affCharFront )`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L614) **assignment_expression** `CEditorSkinCharView::GetView()->m_bEditBack = FALSE`
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L614) **call_expression** `CEditorSkinCharView::GetView()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L616) **call_expression** `m_pSkin->GetSkeleton()`
- [L616](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L616) **if_statement** `if ( m_pSkin->GetSkeleton() )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L618) **call_expression** `m_pSkin->GetSkeleton()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L618) **call_expression** `m_pSkin->GetSkeleton()->FindBone ( m_pSkin->m_strCharFront.c_str() )`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L618) **call_expression** `m_pSkin->m_strCharFront.c_str()`
- [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L618) **init_declarator** `*pBoneCur = m_pSkin->GetSkeleton()->FindBone ( m_pSkin->m_strCharFront.c_str() )`
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L619) **if_statement** `if ( pBoneCur )`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L620) **call_expression** `CEditorSkinCharView::GetView()`
- [L620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L620) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetFrameMatrix( pBoneCur->matCombined )`
- [L623](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L623) **call_expression** `ManualMatrixReset1()`


### CPageVCF::OnBnClickedVcfButtonResetMat1 — [L626–632](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L626-L632)

`void CPageVCF::OnBnClickedVcfButtonResetMat1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L628) **if_statement** `if( !m_pSkin )`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L628) **return_statement** `return;`
- [L628](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L628) **unary_expression** `!m_pSkin`
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L629) **call_expression** `m_pSkin->m_affCharFront.UseAffineMatrix()`
- [L631](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L631) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedVcfButtonBone2 — [L634–648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L634-L648)

`void CPageVCF::OnBnClickedVcfButtonBone2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L636) **if_statement** `if ( !m_pSkin )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L636) **return_statement** `return;`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L636) **unary_expression** `!m_pSkin`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L637) **if_statement** `if ( !m_pData )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L637) **return_statement** `return;`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L637) **unary_expression** `!m_pData`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L639) **call_expression** `g_strPICK_BONE.size()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L639) **if_statement** `if ( !g_strPICK_BONE.size() )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L639) **return_statement** `return;`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L639) **unary_expression** `!g_strPICK_BONE.size()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L641) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L641) **call_expression** `GetSafeHwnd()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L641) **call_expression** `g_strPICK_BONE.c_str()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L641) **init_declarator** `nRETURN = CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>", g_strPICK_BONE.c_str() )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L642) **binary_expression** `nRETURN != IDYES`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L642) **if_statement** `if ( nRETURN != IDYES )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L642) **return_statement** `return;`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L644) **assignment_expression** `m_pSkin->m_strCharBack = g_strPICK_BONE.c_str()`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L644) **call_expression** `g_strPICK_BONE.c_str()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L645) **assignment_expression** `m_pData->m_strCharBack = g_strPICK_BONE.c_str()`
- [L645](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L645) **call_expression** `g_strPICK_BONE.c_str()`
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L647) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedVcfButtonEditmat2 — [L650–666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L650-L666)

`void CPageVCF::OnBnClickedVcfButtonEditmat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L652) **if_statement** `if( !m_pSkin )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L652) **return_statement** `return;`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L652) **unary_expression** `!m_pSkin`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L654) **call_expression** `CEditorSkinCharView::GetView()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L654) **call_expression** `CEditorSkinCharView::GetView()->EditSmatSet( TRUE )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L655) **call_expression** `CEditorSkinCharView::GetView()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L655) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetAffineMatrix( &m_pSkin->m_affCharBack )`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L656) **assignment_expression** `CEditorSkinCharView::GetView()->m_bEditBack = TRUE`
- [L656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L656) **call_expression** `CEditorSkinCharView::GetView()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L658) **call_expression** `m_pSkin->GetSkeleton()`
- [L658](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L658) **if_statement** `if ( m_pSkin->GetSkeleton() )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L660) **call_expression** `m_pSkin->GetSkeleton()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L660) **call_expression** `m_pSkin->GetSkeleton()->FindBone ( m_pSkin->m_strCharBack.c_str() )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L660) **call_expression** `m_pSkin->m_strCharBack.c_str()`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L660) **init_declarator** `*pBoneCur = m_pSkin->GetSkeleton()->FindBone ( m_pSkin->m_strCharBack.c_str() )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L661) **if_statement** `if ( pBoneCur )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L662) **call_expression** `CEditorSkinCharView::GetView()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L662) **call_expression** `CEditorSkinCharView::GetView()->m_DxEditMat.SetFrameMatrix( pBoneCur->matCombined )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L665) **call_expression** `ManualMatrixReset2()`


### CPageVCF::OnBnClickedVcfButtonResetMat2 — [L668–674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L668-L674)

`void CPageVCF::OnBnClickedVcfButtonResetMat2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L670) **if_statement** `if( !m_pSkin )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L670) **return_statement** `return;`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L670) **unary_expression** `!m_pSkin`
- [L671](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L671) **call_expression** `m_pSkin->m_affCharBack.UseAffineMatrix()`
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L673) **call_expression** `DataShow()`


### CPageVCF::OnBnClickedButtonVcfTestSkin — [L676–684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L676-L684)

`void CPageVCF::OnBnClickedButtonVcfTestSkin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L678) **init_declarator** `szFilter = "<string>"`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L679) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L679) **init_declarator** `dlg ( TRUE,"<string>", NULL, OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L680) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSkinCharDataContainer::GetInstance().GetPath()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L680) **call_expression** `DxSkinCharDataContainer::GetInstance()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L680) **call_expression** `DxSkinCharDataContainer::GetInstance().GetPath()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L681) **binary_expression** `dlg.DoModal() != IDOK`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L681) **call_expression** `dlg.DoModal()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L681) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L681) **return_statement** `return;`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L683) **call_expression** `CEditorSkinCharView::GetView()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L683) **call_expression** `CEditorSkinCharView::GetView()->VCFLoadTest( dlg.GetFileName().GetString() )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L683) **call_expression** `dlg.GetFileName()`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L683) **call_expression** `dlg.GetFileName().GetString()`


### CPageVCF::OnBnClickedButtonVcfTestSkinP — [L686–696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L686-L696)

`void CPageVCF::OnBnClickedButtonVcfTestSkinP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L688) **call_expression** `CEditorSkinCharView::GetView()`
- [L688](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L688) **init_declarator** `* pSkin = CEditorSkinCharView::GetView()->m_pVehicleSkin`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L689) **if_statement** `if ( !pSkin )`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L689) **return_statement** `return;`
- [L689](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L689) **unary_expression** `!pSkin`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L691) **init_declarator** `dlg( this, pSkin )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L692) **binary_expression** `dlg.DoModal() == IDOK`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L692) **call_expression** `dlg.DoModal()`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L692) **if_statement** `if( dlg.DoModal() == IDOK )`


### CPageVCF::OnBnClickedButtonVcfTestSkinS — [L698–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L698-L707)

`void CPageVCF::OnBnClickedButtonVcfTestSkinS()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L700) **call_expression** `CEditorSkinCharView::GetView()`
- [L700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L700) **init_declarator** `* pSkin = CEditorSkinCharView::GetView()->m_pVehicleSkin`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L701) **if_statement** `if ( !pSkin )`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L701) **return_statement** `return;`
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L701) **unary_expression** `!pSkin`
- [L703](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L703) **call_expression** `pSkin->ResetAnimationCore()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L705) **binary_expression** `pSkin->GetSkeleton() && pSkin->GetSkeleton()->pBoneRoot`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L705) **call_expression** `pSkin->GetSkeleton()`
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L705) **if_statement** `if ( pSkin->GetSkeleton() && pSkin->GetSkeleton()->pBoneRoot )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L706) **call_expression** `pSkin->GetSkeleton()`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L706) **call_expression** `pSkin->GetSkeleton()->pBoneRoot->ResetBone()`


### CPageVCF::OnBnClickedButtonAniInsertVcf — [L709–754](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L709-L754)

`void CPageVCF::OnBnClickedButtonAniInsertVcf()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L711) **if_statement** `if ( !m_pData )`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L711) **return_statement** `return;`
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L711) **unary_expression** `!m_pData`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L712) **if_statement** `if ( !m_pSkin )`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L712) **return_statement** `return;`
- [L712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L712) **unary_expression** `!m_pSkin`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L714) **call_expression** `GetWin_Text( this, IDC_EDIT_ANI_INSERT_VCF )`
- [L714](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L714) **init_declarator** `strAni = GetWin_Text( this, IDC_EDIT_ANI_INSERT_VCF )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L715) **binary_expression** `strAni.GetLength() <= 0`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L715) **call_expression** `strAni.GetLength()`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L715) **if_statement** `if ( strAni.GetLength() <= 0 )`
- [L715](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L715) **return_statement** `return;`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L717) **call_expression** `strAni.ReverseFind ( "<string>" )`
- [L717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L717) **init_declarator** `nIndex = strAni.ReverseFind ( "<string>" )`
- [L718](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorSkinChar/PageVCF.cpp#L718) **binary_expression** `strAni.Left(nIndex) + "<string>"`
