# RanSource/EditorItem/PageEdit1.cpp — part 1

[Back to file index](PageEdit1.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L5) `EditorItem.h` — relative-exact: [RanSource/EditorItem/EditorItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/EditorItem.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L6) `PageEdit1.h` — relative-exact: [RanSource/EditorItem/PageEdit1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorItem/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L10) `GLStringTable.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L11) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L12) `GLOGIC.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L13) `DxEffcharData.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L14) `DlgCrow.h` — relative-exact: [RanSource/EditorItem/DlgCrow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/DlgCrow.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L15) `DlgSkill.h` — relative-exact: [RanSource/EditorItem/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/DlgSkill.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L16) `DlgMap.h` — relative-exact: [RanSource/EditorItem/DlgMap.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/DlgMap.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L17) `GLMapList.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLMapList.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLMapList.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L18) `SelColorDlg.h` — relative-exact: [RanSource/EditorItem/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SelColorDlg.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L19) `HLibColorValue.h` — basename-candidate: [RanSource/Lib_Helper/HLibColorValue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L20) `.\pageedit1.h` — relative-casefold: [RanSource/EditorItem/PageEdit1.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.h)


## Function list
- [L26–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L26-L36) `CPageEdit1::CPageEdit1(LOGFONT logfont) : CPropertyPage(CPageEdit1::IDD), m_pFont ( NULL )` → [`CPageEdit1`](../../symbols/d9.md#sym-d975dabceb647af912375cba70f415ad1f0c38ee)
- [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L38-L42) `CPageEdit1::~CPageEdit1()` → [`~CPageEdit1`](../../symbols/01.md#sym-0105ae9d83a54792b0ae107ae04bf22e7b5c3766)
- [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L44-L47) `void CPageEdit1::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L127–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L127-L140) `BOOL CPageEdit1::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L142–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L142-L155) `BOOL CPageEdit1::ItemSet ( SITEM* pItem )` → [`ItemSet`](../../symbols/a8.md#sym-a80658406d6024db0bfdca6ee38af6f9c0907ee9)
- [L157–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L157-L160) `void CPageEdit1::ItemClear ()` → [`ItemClear`](../../symbols/cf.md#sym-cf89b057fa8a35d33134343230de829958a02678)
- [L163–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L163-L178) `void CPageEdit1::OnBnClickedButtonPageSave()` → [`OnBnClickedButtonPageSave`](../../symbols/33.md#sym-336f5952aa1acaed56d78a1ccc69914bfaec5d70)
- [L180–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L180-L185) `void CPageEdit1::OnBnClickedButtonPageCancel()` → [`OnBnClickedButtonPageCancel`](../../symbols/cc.md#sym-cce765c62709b09a5beaf2f0603d7a9f99505339)
- [L187–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L187-L201) `void CPageEdit1::OnBnClickedButtonPageNext()` → [`OnBnClickedButtonPageNext`](../../symbols/20.md#sym-206853d39e92b378a880d7227b7596c80a0ac981)
- [L203–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L203-L221) `void CPageEdit1::EnableClass( BOOL bMALE, BOOL bFEMALE )` → [`EnableClass`](../../symbols/29.md#sym-29979c3355db33c01dc54b9a7ff6436aadfdb6f6)
- [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L223-L226) `void CPageEdit1::OnBnClickedButtonAllMale()` → [`OnBnClickedButtonAllMale`](../../symbols/1e.md#sym-1ea9e0454c7d8e052dcede33dd1ffe5948fa8d4e)
- [L228–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L228-L231) `void CPageEdit1::OnBnClickedButtonAllFemale()` → [`OnBnClickedButtonAllFemale`](../../symbols/1f.md#sym-1f8dd28f68a6abbf584907daf00827e28303d09b)
- [L233–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L233-L236) `void CPageEdit1::OnBnClickedButtonAll()` → [`OnBnClickedButtonAll`](../../symbols/e0.md#sym-e080a0ea0285c78cc9bc1722334a19317b6316c9)
- [L238–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L238-L241) `void CPageEdit1::OnBnClickedButtonNothing()` → [`OnBnClickedButtonNothing`](../../symbols/ee.md#sym-eef475a1159155b405c1c87ff23849e958c8948b)
- [L243–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L243-L254) `void CPageEdit1::OnBnClickedButtonApplyM()` → [`OnBnClickedButtonApplyM`](../../symbols/0c.md#sym-0c0c2f0b3ba6aec90863d9b7a29df9d2ff3815f0)
- [L256–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L256-L267) `void CPageEdit1::OnBnClickedButtonClearM()` → [`OnBnClickedButtonClearM`](../../symbols/ab.md#sym-abcb8d2e13fe72e13f2e2b75ca990e8bbca32f19)
- [L269–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L269-L280) `void CPageEdit1::OnBnClickedButtonApplyF()` → [`OnBnClickedButtonApplyF`](../../symbols/c0.md#sym-c09c5ccc2ad48375f15c0aed0dc8985ba7c82bab)
- [L282–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L282-L293) `void CPageEdit1::OnBnClickedButtonClearF()` → [`OnBnClickedButtonClearF`](../../symbols/b9.md#sym-b9a63399ae5d7ecf58346b1a1613c723a7b42341)
- [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L295-L298) `void CPageEdit1::OnBnClickedButtonBrawlerM()` → [`OnBnClickedButtonBrawlerM`](../../symbols/bd.md#sym-bd13cfd515a869a4dbd6bef4e103ddfff7a23001)
- [L300–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L300-L303) `void CPageEdit1::OnBnClickedButtonBrawlerF()` → [`OnBnClickedButtonBrawlerF`](../../symbols/96.md#sym-962cf2dda555339194ae96283491534d310cdbf1)
- [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L305-L308) `void CPageEdit1::OnBnClickedButtonSwordsmanM()` → [`OnBnClickedButtonSwordsmanM`](../../symbols/f1.md#sym-f1b074dbed425bcfe44ff506a1c20db04bc61250)
- [L310–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L310-L313) `void CPageEdit1::OnBnClickedButtonSwordsmanF()` → [`OnBnClickedButtonSwordsmanF`](../../symbols/ce.md#sym-ce1723be6793ca8b97c04276b92dde21668493f6)
- [L315–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L315-L318) `void CPageEdit1::OnBnClickedButtonArcherM()` → [`OnBnClickedButtonArcherM`](../../symbols/a5.md#sym-a50cec5e237b4c36f5b10cc60e7fde8143fb5210)
- [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L320-L323) `void CPageEdit1::OnBnClickedButtonArcherF()` → [`OnBnClickedButtonArcherF`](../../symbols/28.md#sym-281ca6f95bcba130ce1e7e6aa51af963944c7516)
- [L325–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L325-L328) `void CPageEdit1::OnBnClickedButtonShamanM()` → [`OnBnClickedButtonShamanM`](../../symbols/60.md#sym-60d74817d06549a1f18813af41a8bd6ff5624942)
- [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L330-L333) `void CPageEdit1::OnBnClickedButtonShamanF()` → [`OnBnClickedButtonShamanF`](../../symbols/f7.md#sym-f7e24f2db36d2f461e2a0f0d739b7ff552540129)
- [L335–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L335-L338) `void CPageEdit1::OnBnClickedButtonExtremeM()` → [`OnBnClickedButtonExtremeM`](../../symbols/ee.md#sym-eebf1282973685475ac231c45e3ce5c300c0deff)
- [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L340-L343) `void CPageEdit1::OnBnClickedButtonExtremeF()` → [`OnBnClickedButtonExtremeF`](../../symbols/a4.md#sym-a43021f163f67e9dbf90cf50c88341e420a5f56d)
- [L345–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L345-L351) `void CPageEdit1::OnBnClickedButtonSelfbody()` → [`OnBnClickedButtonSelfbody`](../../symbols/36.md#sym-36e680aa02ec5ecaaadccc1862aaf312d4b0f69c)
- [L353–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L353-L359) `void CPageEdit1::OnBnClickedButtonTargetBody()` → [`OnBnClickedButtonTargetBody`](../../symbols/04.md#sym-04ba2aba2176e1947d6d24f2e94c5b21fac63ca7)
- [L361–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L361-L367) `void CPageEdit1::OnBnClickedButtonPartnereffect()` → [`OnBnClickedButtonPartnereffect`](../../symbols/01.md#sym-019ad5e1644f6254c00782562b29afef66ad57d7)
- [L369–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L369-L372) `void CPageEdit1::OnBnClickedButtonPetwear()` → [`OnBnClickedButtonPetwear`](../../symbols/23.md#sym-23bd34569832c434929f0f9c6624bc5b6d850444)
- [L374–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L374-L380) `void CPageEdit1::OnBnClickedButtonRandomoption()` → [`OnBnClickedButtonRandomoption`](../../symbols/52.md#sym-525e9eb542eb8219b6583cb099b961120f9c1117)
- [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L382-L388) `void CPageEdit1::OnBnClickedButtonShapeinven()` → [`OnBnClickedButtonShapeinven`](../../symbols/48.md#sym-48489c279f9c1843bac0089d48860fea910bf852)
- [L390–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L390-L396) `void CPageEdit1::OnBnClickedButtonShapefield()` → [`OnBnClickedButtonShapefield`](../../symbols/fa.md#sym-fab0f551011ec5fbbf871be9d55278e344c6cd59)
- [L398–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L398-L401) `void CPageEdit1::InitType()` → [`InitType`](../../symbols/98.md#sym-983415fcb9f039b59cb2f3866571321c69b87cd9)
- [L403–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L403-L406) `void CPageEdit1::OnCbnSelchangeComboItemtype()` → [`OnCbnSelchangeComboItemtype`](../../symbols/68.md#sym-688453748a84bd11f6511da1b04d430f665ac19a)
- [L408–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L408-L422) `void CPageEdit1::OnBnClickedButtonPetCrowAdd()` → [`OnBnClickedButtonPetCrowAdd`](../../symbols/a6.md#sym-a6ccb9eebcdd483dc1e655d18befa003d971692c)
- [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L424-L427) `void CPageEdit1::OnEnChangeEditPetMid()` → [`OnEnChangeEditPetMid`](../../symbols/21.md#sym-2140c055f806207c0a402a2f3af75a5f0465423f)
- [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L429-L432) `void CPageEdit1::OnEnChangeEditPetSid()` → [`OnEnChangeEditPetSid`](../../symbols/41.md#sym-4154f135c0dac95f76f52bc4a5df87d6640f3142)
- [L434–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L434-L444) `void CPageEdit1::CheckPetCrow()` → [`CheckPetCrow`](../../symbols/e7.md#sym-e7c14e685cdb0d40437ca2381f20db8fd764bb61)
- [L447–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L447-L461) `void CPageEdit1::OnBnClickedButtonSkillScrollAdd()` → [`OnBnClickedButtonSkillScrollAdd`](../../symbols/48.md#sym-48790e84077200c46e3c96824547ffd7ff23b702)
- [L463–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L463-L466) `void CPageEdit1::OnEnChangeEditSkillMid()` → [`OnEnChangeEditSkillMid`](../../symbols/7f.md#sym-7f11fce908985f378d43c05a37936c64ffc275ce)
- [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L468-L471) `void CPageEdit1::OnEnChangeEditSkillSid()` → [`OnEnChangeEditSkillSid`](../../symbols/37.md#sym-378913a6c45090ffea6924594605ed964b1c5b3f)
- [L473–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L473-L483) `void CPageEdit1::CheckSkillScroll()` → [`CheckSkillScroll`](../../symbols/5f.md#sym-5ffdee46136f4fc0662fe3bd020a139ec8184b37)
- [L485–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L485-L499) `void CPageEdit1::OnBnClickedButtonNpcrecAdd()` → [`OnBnClickedButtonNpcrecAdd`](../../symbols/b4.md#sym-b4631b586efc0300f108027451d409b0b690454a)
- [L501–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L501-L504) `void CPageEdit1::OnEnChangeEditMapMid2()` → [`OnEnChangeEditMapMid2`](../../symbols/7f.md#sym-7fdaf7a77d619e018f9db6ef646c79d2dbc06644)
- [L506–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L506-L509) `void CPageEdit1::OnEnChangeEditMapSid2()` → [`OnEnChangeEditMapSid2`](../../symbols/1f.md#sym-1f327347b8bc8700b7937f8953ad18802937f018)
- [L511–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L511-L521) `void CPageEdit1::CheckNpcRecCrow()` → [`CheckNpcRecCrow`](../../symbols/74.md#sym-74f33fb263df9face52074c0a850d246bda7aad8)
- [L524–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L524-L538) `void CPageEdit1::OnBnClickedButtonSpecmapAdd()` → [`OnBnClickedButtonSpecmapAdd`](../../symbols/a6.md#sym-a6e9000963aa7deeef6c1bb8b786fbf00412e50f)
- [L540–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L540-L550) `void CPageEdit1::CheckSpecMap()` → [`CheckSpecMap`](../../symbols/bc.md#sym-bcfa6bad22b34dc0eb1ef622ef1b1c38870f5f2f)
- [L552–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L552-L555) `void CPageEdit1::OnEnChangeEditMapMid()` → [`OnEnChangeEditMapMid`](../../symbols/0c.md#sym-0c93b21b79a075ed1e4730c871dd55be1d09aa86)
- [L557–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L557-L560) `void CPageEdit1::OnEnChangeEditMapSid()` → [`OnEnChangeEditMapSid`](../../symbols/d5.md#sym-d5b7005c828b1d43fdd3778f1e4fa12a04300c6d)
- [L562–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L562-L565) `void CPageEdit1::OnBnClickedButtonGunnerM()` → [`OnBnClickedButtonGunnerM`](../../symbols/3d.md#sym-3d7d13e35580676c9c2192f0458c7fca33832cbb)
- [L567–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L567-L570) `void CPageEdit1::OnBnClickedButtonGunnerF()` → [`OnBnClickedButtonGunnerF`](../../symbols/1d.md#sym-1dc63d50d342b69d60210d743f83333f4b825d1f)
- [L572–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L572-L575) `void CPageEdit1::OnBnClickedButtonBrawlerM2()` → [`OnBnClickedButtonBrawlerM2`](../../symbols/aa.md#sym-aa39ee15a48049eb35c6eb6a728ce6b640bdada2)
- [L577–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L577-L580) `void CPageEdit1::OnBnClickedButtonBrawlerF2()` → [`OnBnClickedButtonBrawlerF2`](../../symbols/ce.md#sym-ce24aae709c0790bc74a3075f84c29b86328cc72)
- [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L582-L585) `void CPageEdit1::OnBnClickedButtonSwordsmanM2()` → [`OnBnClickedButtonSwordsmanM2`](../../symbols/bc.md#sym-bc55b26bb300fbe7c505e66178f63099b946f59b)
- [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L587-L590) `void CPageEdit1::OnBnClickedButtonSwordsmanF2()` → [`OnBnClickedButtonSwordsmanF2`](../../symbols/76.md#sym-76d3776d78a0e8ac09bb0139830814fd4debdb00)
- [L592–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L592-L595) `void CPageEdit1::OnBnClickedButtonArcherM2()` → [`OnBnClickedButtonArcherM2`](../../symbols/7b.md#sym-7b2c590703edb047eb674ede442a23102d2cdc7a)
- [L597–600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L597-L600) `void CPageEdit1::OnBnClickedButtonArcherF2()` → [`OnBnClickedButtonArcherF2`](../../symbols/8e.md#sym-8e380706d4cf93d91933d0bbf0e9bc635236ce60)
- [L602–605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L602-L605) `void CPageEdit1::OnBnClickedButtonShamanM2()` → [`OnBnClickedButtonShamanM2`](../../symbols/cf.md#sym-cf9c0b475ac51654ba8dbb74cd9a534689aabc1a)
- [L607–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L607-L610) `void CPageEdit1::OnBnClickedButtonShamanF2()` → [`OnBnClickedButtonShamanF2`](../../symbols/a8.md#sym-a83fb692a9946260c649045c2cb6135b07b467ec)
- [L612–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L612-L615) `void CPageEdit1::OnBnClickedButtonExtremeM2()` → [`OnBnClickedButtonExtremeM2`](../../symbols/9e.md#sym-9e41dae99788fb013f7700ed4d497a879cc03e78)
- [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L617-L620) `void CPageEdit1::OnBnClickedButtonExtremeF2()` → [`OnBnClickedButtonExtremeF2`](../../symbols/14.md#sym-140a56d2c4a3e433a3b9e5d9bb6a36b2850fb9f1)
- [L622–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L622-L625) `void CPageEdit1::OnBnClickedButtonGunnerM2()` → [`OnBnClickedButtonGunnerM2`](../../symbols/05.md#sym-053e67fc9e5181f68c11b90766837c58ec43c1e9)
- [L627–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L627-L630) `void CPageEdit1::OnBnClickedButtonGunnerF2()` → [`OnBnClickedButtonGunnerF2`](../../symbols/f3.md#sym-f3d08d8df56eb069cde2039fac90c2a060504b40)
- [L632–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L632-L643) `void CPageEdit1::OnBnClickedButtonApplyM2()` → [`OnBnClickedButtonApplyM2`](../../symbols/fe.md#sym-fe8b61fb7d4344c24c3fbcb88d2048d946a243ff)
- [L645–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L645-L656) `void CPageEdit1::OnBnClickedButtonClearM2()` → [`OnBnClickedButtonClearM2`](../../symbols/2c.md#sym-2ce8ff4ede9d19b858e921506c02134bf0b48e01)
- [L658–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L658-L669) `void CPageEdit1::OnBnClickedButtonApplyF2()` → [`OnBnClickedButtonApplyF2`](../../symbols/38.md#sym-38075c6562d5bbb22f86d924c9061af8d5fa0012)
- [L671–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L671-L682) `void CPageEdit1::OnBnClickedButtonClearF2()` → [`OnBnClickedButtonClearF2`](../../symbols/d7.md#sym-d7f5e2ee0c3f6c80232cba9cad7072495e186352)
- [L684–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L684-L687) `void CPageEdit1::OnCbnSelchangeComboVehicle()` → [`OnCbnSelchangeComboVehicle`](../../symbols/e4.md#sym-e4b6fe514560874331a4a183da3af39fa26ab755)
- [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L689-L692) `void CPageEdit1::OnBnClickedButtonAssassinM()` → [`OnBnClickedButtonAssassinM`](../../symbols/4a.md#sym-4ac63fbe96581c26ed139ea72537ac81ef614e6a)
- [L694–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L694-L697) `void CPageEdit1::OnBnClickedButtonAssassinF()` → [`OnBnClickedButtonAssassinF`](../../symbols/42.md#sym-424d767a14db104ab446f6e810921493bcc38edb)
- [L699–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L699-L702) `void CPageEdit1::OnBnClickedButtonTrickerM()` → [`OnBnClickedButtonTrickerM`](../../symbols/af.md#sym-af6709a08f9b3e711164e7a528e2aed00fe2354d)
- [L704–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L704-L707) `void CPageEdit1::OnBnClickedButtonTrickerF()` → [`OnBnClickedButtonTrickerF`](../../symbols/3c.md#sym-3c7aa01e89b855952ebc7c93ed327e34470a5f6f)
- [L709–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L709-L712) `void CPageEdit1::OnBnClickedButtonAssassinM2()` → [`OnBnClickedButtonAssassinM2`](../../symbols/d4.md#sym-d4c75561ccd5a96e369af682b69ab86961f46b30)
- [L714–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L714-L717) `void CPageEdit1::OnBnClickedButtonAssassinF2()` → [`OnBnClickedButtonAssassinF2`](../../symbols/e8.md#sym-e8035d4be217cf2c8614ccc72cb2dbc453bffba9)
- [L719–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L719-L722) `void CPageEdit1::OnBnClickedButtonTrickerM2()` → [`OnBnClickedButtonTrickerM2`](../../symbols/99.md#sym-9977ed37e115411888b7443978b1a53bec2124fe)
- [L724–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L724-L727) `void CPageEdit1::OnBnClickedButtonTrickerF2()` → [`OnBnClickedButtonTrickerF2`](../../symbols/cd.md#sym-cd009489bd8904b1f9dee6559bbba050cad2b210)
- [L729–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L729-L744) `void CPageEdit1::OnBnClickedButtonVehicleDefaultColor1()` → [`OnBnClickedButtonVehicleDefaultColor1`](../../symbols/26.md#sym-260d3f7edd1aefcd94632486e5c298f85dff26f2)
- [L746–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L746-L761) `void CPageEdit1::OnBnClickedButtonVehicleDefaultColor2()` → [`OnBnClickedButtonVehicleDefaultColor2`](../../symbols/5f.md#sym-5ff909d3763ef009145dfa92980d2d30d48332cd)
- [L763–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L763-L778) `void CPageEdit1::OnBnClickedButtonItemDefaultColor1()` → [`OnBnClickedButtonItemDefaultColor1`](../../symbols/54.md#sym-54ce325d5f1bccaaf23c3d19d1272421503ef946)
- [L780–795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L780-L795) `void CPageEdit1::OnBnClickedButtonItemDefaultColor2()` → [`OnBnClickedButtonItemDefaultColor2`](../../symbols/8c.md#sym-8c3e36e3b14e7b0d8d6714a73bf528f375b6d7bf)


### CPageEdit1::CPageEdit1 — [L26–36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L26-L36)

`CPageEdit1::CPageEdit1(LOGFONT logfont) : CPropertyPage(CPageEdit1::IDD), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L30) **assignment_expression** `m_bDlgInit = FALSE`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L31) **assignment_expression** `m_pFont = new CFont()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L31) **new_expression** `new CFont()`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L32) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L34) **assignment_expression** `m_pItem = NULL`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L35) **assignment_expression** `m_pDummyItem = new SITEM`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L35) **new_expression** `new SITEM`


### CPageEdit1::~CPageEdit1 — [L38–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L38-L42)

`CPageEdit1::~CPageEdit1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L40) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L41) **call_expression** `SAFE_DELETE ( m_pDummyItem )`


### CPageEdit1::DoDataExchange — [L44–47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L44-L47)

`void CPageEdit1::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L46) **call_expression** `CPropertyPage::DoDataExchange(pDX)`


### CPageEdit1::OnInitDialog — [L127–140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L127-L140)

`BOOL CPageEdit1::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L129) **call_expression** `CPropertyPage::OnInitDialog()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L130) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L131) **assignment_expression** `m_bDlgInit = TRUE`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L133) **call_expression** `m_MapsList.CleanUp()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L134) **call_expression** `m_MapsList.LoadMapsListFile( "<string>" )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L136) **call_expression** `DataDefault()`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L137) **call_expression** `DataShow()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L139) **return_statement** `return TRUE;`


### CPageEdit1::ItemSet — [L142–155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L142-L155)

`BOOL CPageEdit1::ItemSet ( SITEM* pItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L144) **if_statement** `if ( m_pItem )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L144) **return_statement** `return FALSE;`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L145) **assignment_expression** `m_pItem = pItem`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L146) **assignment_expression** `*m_pDummyItem = *m_pItem`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L148) **if_statement** `if ( m_bDlgInit )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L150) **call_expression** `DataDefault()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L151) **call_expression** `DataShow()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L154) **return_statement** `return TRUE;`


### CPageEdit1::ItemClear — [L157–160](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L157-L160)

`void CPageEdit1::ItemClear ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L159) **assignment_expression** `m_pItem = NULL`


### CPageEdit1::OnBnClickedButtonPageSave — [L163–178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L163-L178)

`void CPageEdit1::OnBnClickedButtonPageSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L165) **call_expression** `DataSave()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L165) **if_statement** `if ( !DataSave() )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L165) **return_statement** `return;`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L165) **unary_expression** `!DataSave()`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L168) **assignment_expression** `sItemNode.m_sItem = *m_pDummyItem`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L170) **call_expression** `GLItemMan::GetInstance()`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L170) **call_expression** `GLItemMan::GetInstance().InsertItem ( m_pDummyItem->sBasicOp.sNativeID, &sItemNode )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L171) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L171) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L171) **init_declarator** `strNAME = GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L172) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L172) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L172) **init_declarator** `strDESC = GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L173) **call_expression** `GLStringTable::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L173) **call_expression** `GLStringTable::GetInstance().InsertString ( m_pDummyItem->sBasicOp.strName, strNAME, GLStringTable::ITEM )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L174) **call_expression** `GLStringTable::GetInstance()`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L174) **call_expression** `GLStringTable::GetInstance().InsertString ( m_pDummyItem->sBasicOp.strComment, strDESC, GLStringTable::ITEM )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L176) **assignment_expression** `m_pItem = NULL`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L177) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`


### CPageEdit1::OnBnClickedButtonPageCancel — [L180–185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L180-L185)

`void CPageEdit1::OnBnClickedButtonPageCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L182) **assignment_expression** `m_pItem = NULL`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L183) **if_statement** `if ( m_pSheetTab )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L184) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`


### CPageEdit1::OnBnClickedButtonPageNext — [L187–201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L187-L201)

`void CPageEdit1::OnBnClickedButtonPageNext()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L189) **call_expression** `DataSave()`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L189) **if_statement** `if ( !DataSave() )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L189) **return_statement** `return;`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L189) **unary_expression** `!DataSave()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L192) **assignment_expression** `sItemNode.m_sItem = *m_pDummyItem`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L193) **call_expression** `GLItemMan::GetInstance()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L193) **call_expression** `GLItemMan::GetInstance().InsertItem ( m_pDummyItem->sBasicOp.sNativeID, &sItemNode )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L194) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L194) **call_expression** `GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L194) **init_declarator** `strNAME = GetWin_Text(this, IDC_EDIT_NAME2 ).GetString()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L195) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L195) **call_expression** `GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L195) **init_declarator** `strDESC = GetWin_Text(this, IDC_EDIT_COMMENT2 ).GetString()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L196) **call_expression** `GLStringTable::GetInstance()`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L196) **call_expression** `GLStringTable::GetInstance().InsertString ( m_pDummyItem->sBasicOp.strName, strNAME, GLStringTable::ITEM )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L197) **call_expression** `GLStringTable::GetInstance()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L197) **call_expression** `GLStringTable::GetInstance().InsertString ( m_pDummyItem->sBasicOp.strComment, strDESC, GLStringTable::ITEM )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L199) **call_expression** `m_pSheetTab->ActivePageEdit2( m_CallPage, m_pItem )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L200) **assignment_expression** `m_pItem = NULL`


### CPageEdit1::EnableClass — [L203–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L203-L221)

`void CPageEdit1::EnableClass( BOOL bMALE, BOOL bFEMALE )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L205) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_BRAWLER_M, bMALE )`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L206) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SWORDSMAN_M, bMALE )`
- [L207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L207) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ARCHER_M, bMALE )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L208) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SHAMAN_M, bMALE )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L209) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_EXTREME_M, bMALE )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L210) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_BRAWLER_F, bFEMALE )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L211) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SWORDSMAN_F, bFEMALE )`
- [L212](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L212) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ARCHER_F, bFEMALE )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L213) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_SHAMAN_F, bFEMALE )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L214) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_EXTREME_F, bFEMALE )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L215) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_GUNNER_M, bMALE )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L216) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_GUNNER_F, bFEMALE )`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L217) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ASSASSIN_M, bMALE )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L218) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_ASSASSIN_F, bFEMALE )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L219) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_TRICKER_M, bMALE )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L220) **call_expression** `SetWin_Check ( this, IDC_CHECK_REQ_CLASS_TRICKER_F, bFEMALE )`


### CPageEdit1::OnBnClickedButtonAllMale — [L223–226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L223-L226)

`void CPageEdit1::OnBnClickedButtonAllMale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L225) **call_expression** `EnableClass( TRUE, FALSE )`


### CPageEdit1::OnBnClickedButtonAllFemale — [L228–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L228-L231)

`void CPageEdit1::OnBnClickedButtonAllFemale()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L230) **call_expression** `EnableClass( FALSE, TRUE )`


### CPageEdit1::OnBnClickedButtonAll — [L233–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L233-L236)

`void CPageEdit1::OnBnClickedButtonAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L235) **call_expression** `EnableClass( TRUE, TRUE )`


### CPageEdit1::OnBnClickedButtonNothing — [L238–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L238-L241)

`void CPageEdit1::OnBnClickedButtonNothing()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L240) **call_expression** `EnableClass( FALSE, FALSE )`


### CPageEdit1::OnBnClickedButtonApplyM — [L243–254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L243-L254)

`void CPageEdit1::OnBnClickedButtonApplyM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L245) **call_expression** `GetWin_Text( this, IDC_EDIT_APPLY_M )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L245) **init_declarator** `strTEXT = GetWin_Text( this, IDC_EDIT_APPLY_M )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L246) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_M, strTEXT.c_str() )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L246) **call_expression** `strTEXT.c_str()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L247) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_M, strTEXT.c_str() )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L247) **call_expression** `strTEXT.c_str()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L248) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_M, strTEXT.c_str() )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L248) **call_expression** `strTEXT.c_str()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L249) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_M, strTEXT.c_str() )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L249) **call_expression** `strTEXT.c_str()`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L250) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_M, strTEXT.c_str() )`
- [L250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L250) **call_expression** `strTEXT.c_str()`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L251) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_M, strTEXT.c_str() )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L251) **call_expression** `strTEXT.c_str()`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L252) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_M, strTEXT.c_str() )`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L252) **call_expression** `strTEXT.c_str()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L253) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_M, strTEXT.c_str() )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L253) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonClearM — [L256–267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L256-L267)

`void CPageEdit1::OnBnClickedButtonClearM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L258) **init_declarator** `strTEXT = "<string>"`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L259) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_M, strTEXT.c_str() )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L259) **call_expression** `strTEXT.c_str()`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L260) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_M, strTEXT.c_str() )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L260) **call_expression** `strTEXT.c_str()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L261) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_M, strTEXT.c_str() )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L261) **call_expression** `strTEXT.c_str()`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L262) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_M, strTEXT.c_str() )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L262) **call_expression** `strTEXT.c_str()`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L263) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_M, strTEXT.c_str() )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L263) **call_expression** `strTEXT.c_str()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L264) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_M, strTEXT.c_str() )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L264) **call_expression** `strTEXT.c_str()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L265) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_M, strTEXT.c_str() )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L265) **call_expression** `strTEXT.c_str()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L266) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_M, strTEXT.c_str() )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L266) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonApplyF — [L269–280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L269-L280)

`void CPageEdit1::OnBnClickedButtonApplyF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L271) **call_expression** `GetWin_Text( this, IDC_EDIT_APPLY_F )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L271) **init_declarator** `strTEXT = GetWin_Text( this, IDC_EDIT_APPLY_F )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L272) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_F, strTEXT.c_str() )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L272) **call_expression** `strTEXT.c_str()`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L273) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_F, strTEXT.c_str() )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L273) **call_expression** `strTEXT.c_str()`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L274) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_F, strTEXT.c_str() )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L274) **call_expression** `strTEXT.c_str()`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L275) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_F, strTEXT.c_str() )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L275) **call_expression** `strTEXT.c_str()`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L276) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_F, strTEXT.c_str() )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L276) **call_expression** `strTEXT.c_str()`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L277) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_F, strTEXT.c_str() )`
- [L277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L277) **call_expression** `strTEXT.c_str()`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L278) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_F, strTEXT.c_str() )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L278) **call_expression** `strTEXT.c_str()`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L279) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_F, strTEXT.c_str() )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L279) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonClearF — [L282–293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L282-L293)

`void CPageEdit1::OnBnClickedButtonClearF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L284) **init_declarator** `strTEXT = "<string>"`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L285) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_F, strTEXT.c_str() )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L285) **call_expression** `strTEXT.c_str()`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L286) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_F, strTEXT.c_str() )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L286) **call_expression** `strTEXT.c_str()`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L287) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_F, strTEXT.c_str() )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L287) **call_expression** `strTEXT.c_str()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L288) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_F, strTEXT.c_str() )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L288) **call_expression** `strTEXT.c_str()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L289) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_F, strTEXT.c_str() )`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L289) **call_expression** `strTEXT.c_str()`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L290) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_F, strTEXT.c_str() )`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L290) **call_expression** `strTEXT.c_str()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L291) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_F, strTEXT.c_str() )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L291) **call_expression** `strTEXT.c_str()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L292) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_F, strTEXT.c_str() )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L292) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonBrawlerM — [L295–298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L295-L298)

`void CPageEdit1::OnBnClickedButtonBrawlerM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L297) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_BRAWLER_M)`


### CPageEdit1::OnBnClickedButtonBrawlerF — [L300–303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L300-L303)

`void CPageEdit1::OnBnClickedButtonBrawlerF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L302) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_BRAWLER_F)`


### CPageEdit1::OnBnClickedButtonSwordsmanM — [L305–308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L305-L308)

`void CPageEdit1::OnBnClickedButtonSwordsmanM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L307) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SWORDSMAN_M)`


### CPageEdit1::OnBnClickedButtonSwordsmanF — [L310–313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L310-L313)

`void CPageEdit1::OnBnClickedButtonSwordsmanF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L312) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SWORDSMAN_F)`


### CPageEdit1::OnBnClickedButtonArcherM — [L315–318](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L315-L318)

`void CPageEdit1::OnBnClickedButtonArcherM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L317) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ARCHER_M)`


### CPageEdit1::OnBnClickedButtonArcherF — [L320–323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L320-L323)

`void CPageEdit1::OnBnClickedButtonArcherF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L322) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ARCHER_F)`


### CPageEdit1::OnBnClickedButtonShamanM — [L325–328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L325-L328)

`void CPageEdit1::OnBnClickedButtonShamanM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L327) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SHAMAN_M)`


### CPageEdit1::OnBnClickedButtonShamanF — [L330–333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L330-L333)

`void CPageEdit1::OnBnClickedButtonShamanF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L332) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SHAMAN_F)`


### CPageEdit1::OnBnClickedButtonExtremeM — [L335–338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L335-L338)

`void CPageEdit1::OnBnClickedButtonExtremeM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L337) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_EXTREME_M)`


### CPageEdit1::OnBnClickedButtonExtremeF — [L340–343](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L340-L343)

`void CPageEdit1::OnBnClickedButtonExtremeF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L342](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L342) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_EXTREME_F)`


### CPageEdit1::OnBnClickedButtonSelfbody — [L345–351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L345-L351)

`void CPageEdit1::OnBnClickedButtonSelfbody()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L347) **init_declarator** `szFilter = "<string>"`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L348) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L348) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L349) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L349) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L349) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **binary_expression** `dlg.DoModal() == IDOK`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **call_expression** `SetWin_Text ( this, IDC_EDIT_EFFECT_SELFBODY, dlg.GetFileName().GetString() )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **call_expression** `dlg.DoModal()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **call_expression** `dlg.GetFileName()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **call_expression** `dlg.GetFileName().GetString()`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L350) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::OnBnClickedButtonTargetBody — [L353–359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L353-L359)

`void CPageEdit1::OnBnClickedButtonTargetBody()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L355](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L355) **init_declarator** `szFilter = "<string>"`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L356) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L356](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L356) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L357) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L357) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L357) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **binary_expression** `dlg.DoModal() == IDOK`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **call_expression** `SetWin_Text ( this, IDC_EDIT_EFFECT_TARGETBODY, dlg.GetFileName().GetString() )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **call_expression** `dlg.DoModal()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **call_expression** `dlg.GetFileName()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **call_expression** `dlg.GetFileName().GetString()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L358) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::OnBnClickedButtonPartnereffect — [L361–367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L361-L367)

`void CPageEdit1::OnBnClickedButtonPartnereffect()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L363) **init_declarator** `szFilter = "<string>"`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L364) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L364) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L365) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L365) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L365) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **binary_expression** `dlg.DoModal() == IDOK`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **call_expression** `SetWin_Text ( this, IDC_EDIT_EFFECT_TARGET, dlg.GetFileName().GetString() )`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **call_expression** `dlg.DoModal()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **call_expression** `dlg.GetFileName()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **call_expression** `dlg.GetFileName().GetString()`
- [L366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L366) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::OnBnClickedButtonPetwear — [L369–372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L369-L372)

`void CPageEdit1::OnBnClickedButtonPetwear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L371) **call_expression** `LoadWearingfile(IDC_EDIT_PETWEAR)`


### CPageEdit1::OnBnClickedButtonRandomoption — [L374–380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L374-L380)

`void CPageEdit1::OnBnClickedButtonRandomoption()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L376) **init_declarator** `szFilter = "<string>"`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L377) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L377) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L378) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetServerPath ()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L378) **call_expression** `GLOGIC::GetServerPath ()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **binary_expression** `dlg.DoModal() == IDOK`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **call_expression** `SetWin_Text ( this, IDC_EDIT_RANDOM_OPTION, dlg.GetFileName().GetString() )`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **call_expression** `dlg.DoModal()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **call_expression** `dlg.GetFileName()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **call_expression** `dlg.GetFileName().GetString()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L379) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::OnBnClickedButtonShapeinven — [L382–388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L382-L388)

`void CPageEdit1::OnBnClickedButtonShapeinven()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L384) **init_declarator** `szFilter = "<string>"`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L385) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L385) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L386) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = TextureManager::GetTexturePath()`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L386) **call_expression** `TextureManager::GetTexturePath()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **binary_expression** `dlg.DoModal() == IDOK`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **call_expression** `SetWin_Text ( this, IDC_EDIT_INVENTORY, dlg.GetFileName().GetString() )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **call_expression** `dlg.DoModal()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **call_expression** `dlg.GetFileName()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **call_expression** `dlg.GetFileName().GetString()`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L387) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::OnBnClickedButtonShapefield — [L390–396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L390-L396)

`void CPageEdit1::OnBnClickedButtonShapefield()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L392) **init_declarator** `szFilter = "<string>"`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L393) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L393) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L394) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxSimpleMeshMan::GetInstance().GetPath ()`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L394) **call_expression** `DxSimpleMeshMan::GetInstance()`
- [L394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L394) **call_expression** `DxSimpleMeshMan::GetInstance().GetPath ()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **binary_expression** `dlg.DoModal() == IDOK`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **call_expression** `SetWin_Text ( this, IDC_EDIT_FIELD, dlg.GetFileName().GetString() )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **call_expression** `dlg.DoModal()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **call_expression** `dlg.GetFileName()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **call_expression** `dlg.GetFileName().GetString()`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L395) **if_statement** `if ( dlg.DoModal() == IDOK )`


### CPageEdit1::InitType — [L398–401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L398-L401)

`void CPageEdit1::InitType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L400) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_ITEMTYPE )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L400) **call_expression** `static_cast<EMITEM_TYPE>( GetWin_Combo_Sel( this, IDC_COMBO_ITEMTYPE ) )`
- [L400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L400) **init_declarator** `emTYPE = static_cast<EMITEM_TYPE>( GetWin_Combo_Sel( this, IDC_COMBO_ITEMTYPE ) )`


### CPageEdit1::OnCbnSelchangeComboItemtype — [L403–406](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L403-L406)

`void CPageEdit1::OnCbnSelchangeComboItemtype()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L405) **call_expression** `InitType()`


### CPageEdit1::OnBnClickedButtonPetCrowAdd — [L408–422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L408-L422)

`void CPageEdit1::OnBnClickedButtonPetCrowAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L411) **binary_expression** `dlg.DoModal() == IDOK`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L411) **call_expression** `dlg.DoModal()`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L411) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L413) **init_declarator** `sID = dlg.m_SELECTED`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L414) **call_expression** `GLCrowDataMan::GetInstance()`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L414) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( sID )`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L414) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( sID )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L415) **if_statement** `if ( pCROW )`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L417) **call_expression** `SetWin_Num_int( this, IDC_EDIT_PET_MID, pCROW->m_sBasic.sNativeID.wMainID )`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L418) **call_expression** `SetWin_Num_int( this, IDC_EDIT_PET_SID, pCROW->m_sBasic.sNativeID.wSubID )`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L419) **call_expression** `CheckPetCrow()`


### CPageEdit1::OnEnChangeEditPetMid — [L424–427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L424-L427)

`void CPageEdit1::OnEnChangeEditPetMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L426) **call_expression** `CheckPetCrow()`


### CPageEdit1::OnEnChangeEditPetSid — [L429–432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L429-L432)

`void CPageEdit1::OnEnChangeEditPetSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L431) **call_expression** `CheckPetCrow()`


### CPageEdit1::CheckPetCrow — [L434–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L434-L444)

`void CPageEdit1::CheckPetCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L436) **call_expression** `GetWin_Num_int( this, IDC_EDIT_PET_MID )`
- [L436](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L436) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_PET_MID )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L437) **call_expression** `GetWin_Num_int( this, IDC_EDIT_PET_SID )`
- [L437](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L437) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_PET_SID )`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L439) **init_declarator** `strNAME = "<string>"`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L440) **call_expression** `GLCrowDataMan::GetInstance()`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L440) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L440) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L441) **if_statement** `if ( pCROW )`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L442) **assignment_expression** `strNAME = pCROW->GetName()`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L442) **call_expression** `pCROW->GetName()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L443) **call_expression** `SetWin_Text( this, IDC_EDIT_PET_NAME, strNAME.c_str() )`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L443) **call_expression** `strNAME.c_str()`


### CPageEdit1::OnBnClickedButtonSkillScrollAdd — [L447–461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L447-L461)

`void CPageEdit1::OnBnClickedButtonSkillScrollAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L450) **binary_expression** `dlg.DoModal() == IDOK`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L450) **call_expression** `dlg.DoModal()`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L450) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L452) **init_declarator** `sID = dlg.m_SELECTED`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L453) **call_expression** `GLSkillMan::GetInstance()`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L453) **call_expression** `GLSkillMan::GetInstance().GetData( sID )`
- [L453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L453) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( sID )`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L454) **if_statement** `if ( pSKILL )`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L456) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SKILL_MID, pSKILL->m_sBASIC.sNATIVEID.wMainID )`
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L457) **call_expression** `SetWin_Num_int( this, IDC_EDIT_SKILL_SID, pSKILL->m_sBASIC.sNATIVEID.wSubID )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L458) **call_expression** `CheckSkillScroll()`


### CPageEdit1::OnEnChangeEditSkillMid — [L463–466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L463-L466)

`void CPageEdit1::OnEnChangeEditSkillMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L465) **call_expression** `CheckSkillScroll()`


### CPageEdit1::OnEnChangeEditSkillSid — [L468–471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L468-L471)

`void CPageEdit1::OnEnChangeEditSkillSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L470) **call_expression** `CheckSkillScroll()`


### CPageEdit1::CheckSkillScroll — [L473–483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L473-L483)

`void CPageEdit1::CheckSkillScroll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L475) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SKILL_MID )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L475) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_SKILL_MID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L476) **call_expression** `GetWin_Num_int( this, IDC_EDIT_SKILL_SID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L476) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_SKILL_SID )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L478) **init_declarator** `strNAME = "<string>"`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L479) **call_expression** `GLSkillMan::GetInstance()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L479) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L479) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L480) **if_statement** `if ( pSKILL )`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L481) **assignment_expression** `strNAME = pSKILL->GetName()`
- [L481](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L481) **call_expression** `pSKILL->GetName()`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L482) **call_expression** `SetWin_Text( this, IDC_EDIT_SKILL_NAME, strNAME.c_str() )`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L482) **call_expression** `strNAME.c_str()`


### CPageEdit1::OnBnClickedButtonNpcrecAdd — [L485–499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L485-L499)

`void CPageEdit1::OnBnClickedButtonNpcrecAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L488) **binary_expression** `dlg.DoModal() == IDOK`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L488) **call_expression** `dlg.DoModal()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L488) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L490) **init_declarator** `sID = dlg.m_SELECTED`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L491) **call_expression** `GLCrowDataMan::GetInstance()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L491) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( sID )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L491) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( sID )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L492) **if_statement** `if ( pCROW )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L494) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MAP_MID2, pCROW->m_sBasic.sNativeID.wMainID )`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L495) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MAP_SID2, pCROW->m_sBasic.sNativeID.wSubID )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L496) **call_expression** `CheckNpcRecCrow()`


### CPageEdit1::OnEnChangeEditMapMid2 — [L501–504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L501-L504)

`void CPageEdit1::OnEnChangeEditMapMid2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L503) **call_expression** `CheckNpcRecCrow()`


### CPageEdit1::OnEnChangeEditMapSid2 — [L506–509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L506-L509)

`void CPageEdit1::OnEnChangeEditMapSid2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L508) **call_expression** `CheckNpcRecCrow()`


### CPageEdit1::CheckNpcRecCrow — [L511–521](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L511-L521)

`void CPageEdit1::CheckNpcRecCrow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L513) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MAP_MID2 )`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L513) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_MAP_MID2 )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L514) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MAP_SID2 )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L514) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_MAP_SID2 )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L516) **init_declarator** `strNAME = "<string>"`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L517) **call_expression** `GLCrowDataMan::GetInstance()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L517) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L517) **init_declarator** `pCROW = GLCrowDataMan::GetInstance().GetCrowData( wMID, wSID )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L518) **if_statement** `if ( pCROW )`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L519) **assignment_expression** `strNAME = pCROW->GetName()`
- [L519](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L519) **call_expression** `pCROW->GetName()`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L520) **call_expression** `SetWin_Text( this, IDC_EDIT_MAP_NAME2, strNAME.c_str() )`
- [L520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L520) **call_expression** `strNAME.c_str()`


### CPageEdit1::OnBnClickedButtonSpecmapAdd — [L524–538](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L524-L538)

`void CPageEdit1::OnBnClickedButtonSpecmapAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L527) **binary_expression** `dlg.DoModal() == IDOK`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L527) **call_expression** `dlg.DoModal()`
- [L527](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L527) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L529) **call_expression** `m_MapsList.FindMapNode( dlg.m_SELECTED )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L529) **init_declarator** `* pNode = m_MapsList.FindMapNode( dlg.m_SELECTED )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L530) **if_statement** `if ( pNode )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L532) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MAP_MID, pNode->sNativeID.wMainID )`
- [L533](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L533) **call_expression** `SetWin_Num_int( this, IDC_EDIT_MAP_SID, pNode->sNativeID.wSubID )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L535) **call_expression** `CheckSpecMap()`


### CPageEdit1::CheckSpecMap — [L540–550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L540-L550)

`void CPageEdit1::CheckSpecMap()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L543) **assignment_expression** `sID.wMainID = GetWin_Num_int( this, IDC_EDIT_MAP_MID )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L543) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MAP_MID )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L544) **assignment_expression** `sID.wSubID = GetWin_Num_int( this, IDC_EDIT_MAP_SID )`
- [L544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L544) **call_expression** `GetWin_Num_int( this, IDC_EDIT_MAP_SID )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L546) **init_declarator** `strTEXT = "<string>"`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L547) **call_expression** `m_MapsList.FindMapNode( sID )`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L547) **init_declarator** `* pNode = m_MapsList.FindMapNode( sID )`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L548) **assignment_expression** `strTEXT = pNode->strMapName.c_str()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L548) **call_expression** `pNode->strMapName.c_str()`
- [L548](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L548) **if_statement** `if ( pNode )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L549) **call_expression** `SetWin_Text( this, IDC_EDIT_MAP_NAME, strTEXT.c_str() )`
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L549) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnEnChangeEditMapMid — [L552–555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L552-L555)

`void CPageEdit1::OnEnChangeEditMapMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L554) **call_expression** `CheckSpecMap()`


### CPageEdit1::OnEnChangeEditMapSid — [L557–560](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L557-L560)

`void CPageEdit1::OnEnChangeEditMapSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L559) **call_expression** `CheckSpecMap()`


### CPageEdit1::OnBnClickedButtonGunnerM — [L562–565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L562-L565)

`void CPageEdit1::OnBnClickedButtonGunnerM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L564) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_GUNNER_M)`


### CPageEdit1::OnBnClickedButtonGunnerF — [L567–570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L567-L570)

`void CPageEdit1::OnBnClickedButtonGunnerF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L569](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L569) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_GUNNER_F)`


### CPageEdit1::OnBnClickedButtonBrawlerM2 — [L572–575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L572-L575)

`void CPageEdit1::OnBnClickedButtonBrawlerM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L574) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_BRAWLER_M2 )`


### CPageEdit1::OnBnClickedButtonBrawlerF2 — [L577–580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L577-L580)

`void CPageEdit1::OnBnClickedButtonBrawlerF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L579) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_BRAWLER_F2 )`


### CPageEdit1::OnBnClickedButtonSwordsmanM2 — [L582–585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L582-L585)

`void CPageEdit1::OnBnClickedButtonSwordsmanM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L584) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SWORDSMAN_M2 )`


### CPageEdit1::OnBnClickedButtonSwordsmanF2 — [L587–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L587-L590)

`void CPageEdit1::OnBnClickedButtonSwordsmanF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L589) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SWORDSMAN_F2 )`


### CPageEdit1::OnBnClickedButtonArcherM2 — [L592–595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L592-L595)

`void CPageEdit1::OnBnClickedButtonArcherM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L594) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ARCHER_M2 )`


### CPageEdit1::OnBnClickedButtonArcherF2 — [L597–600](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L597-L600)

`void CPageEdit1::OnBnClickedButtonArcherF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L599) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ARCHER_F2 )`


### CPageEdit1::OnBnClickedButtonShamanM2 — [L602–605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L602-L605)

`void CPageEdit1::OnBnClickedButtonShamanM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L604](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L604) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SHAMAN_M2 )`


### CPageEdit1::OnBnClickedButtonShamanF2 — [L607–610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L607-L610)

`void CPageEdit1::OnBnClickedButtonShamanF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L609](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L609) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_SHAMAN_F2 )`


### CPageEdit1::OnBnClickedButtonExtremeM2 — [L612–615](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L612-L615)

`void CPageEdit1::OnBnClickedButtonExtremeM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L614) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_EXTREME_M2 )`


### CPageEdit1::OnBnClickedButtonExtremeF2 — [L617–620](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L617-L620)

`void CPageEdit1::OnBnClickedButtonExtremeF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L619](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L619) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_EXTREME_F2 )`


### CPageEdit1::OnBnClickedButtonGunnerM2 — [L622–625](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L622-L625)

`void CPageEdit1::OnBnClickedButtonGunnerM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L624](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L624) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_GUNNER_M2 )`


### CPageEdit1::OnBnClickedButtonGunnerF2 — [L627–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L627-L630)

`void CPageEdit1::OnBnClickedButtonGunnerF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L629) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_GUNNER_F2 )`


### CPageEdit1::OnBnClickedButtonApplyM2 — [L632–643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L632-L643)

`void CPageEdit1::OnBnClickedButtonApplyM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L634) **call_expression** `GetWin_Text( this, IDC_EDIT_APPLY_M2 )`
- [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L634) **init_declarator** `strTEXT = GetWin_Text( this, IDC_EDIT_APPLY_M2 )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L635) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_M2, strTEXT.c_str() )`
- [L635](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L635) **call_expression** `strTEXT.c_str()`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L636) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_M2, strTEXT.c_str() )`
- [L636](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L636) **call_expression** `strTEXT.c_str()`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L637) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_M2, strTEXT.c_str() )`
- [L637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L637) **call_expression** `strTEXT.c_str()`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L638) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_M2, strTEXT.c_str() )`
- [L638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L638) **call_expression** `strTEXT.c_str()`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L639) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_M2, strTEXT.c_str() )`
- [L639](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L639) **call_expression** `strTEXT.c_str()`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L640) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_M2, strTEXT.c_str() )`
- [L640](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L640) **call_expression** `strTEXT.c_str()`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L641) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_M2, strTEXT.c_str() )`
- [L641](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L641) **call_expression** `strTEXT.c_str()`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L642) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_M2, strTEXT.c_str() )`
- [L642](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L642) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonClearM2 — [L645–656](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L645-L656)

`void CPageEdit1::OnBnClickedButtonClearM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L647](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L647) **init_declarator** `strTEXT = "<string>"`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L648) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_M2, strTEXT.c_str() )`
- [L648](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L648) **call_expression** `strTEXT.c_str()`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L649) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_M2, strTEXT.c_str() )`
- [L649](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L649) **call_expression** `strTEXT.c_str()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L650) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_M2, strTEXT.c_str() )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L650) **call_expression** `strTEXT.c_str()`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L651) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_M2, strTEXT.c_str() )`
- [L651](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L651) **call_expression** `strTEXT.c_str()`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L652) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_M2, strTEXT.c_str() )`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L652) **call_expression** `strTEXT.c_str()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L653) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_M2, strTEXT.c_str() )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L653) **call_expression** `strTEXT.c_str()`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L654) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_M2, strTEXT.c_str() )`
- [L654](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L654) **call_expression** `strTEXT.c_str()`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L655) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_M2, strTEXT.c_str() )`
- [L655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L655) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonApplyF2 — [L658–669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L658-L669)

`void CPageEdit1::OnBnClickedButtonApplyF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L660) **call_expression** `GetWin_Text( this, IDC_EDIT_APPLY_F2 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L660) **init_declarator** `strTEXT = GetWin_Text( this, IDC_EDIT_APPLY_F2 )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L661) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_F2, strTEXT.c_str() )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L661) **call_expression** `strTEXT.c_str()`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L662) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_F2, strTEXT.c_str() )`
- [L662](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L662) **call_expression** `strTEXT.c_str()`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L663) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_F2, strTEXT.c_str() )`
- [L663](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L663) **call_expression** `strTEXT.c_str()`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L664) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_F2, strTEXT.c_str() )`
- [L664](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L664) **call_expression** `strTEXT.c_str()`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L665) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_F2, strTEXT.c_str() )`
- [L665](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L665) **call_expression** `strTEXT.c_str()`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L666) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_F2, strTEXT.c_str() )`
- [L666](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L666) **call_expression** `strTEXT.c_str()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L667) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_F2, strTEXT.c_str() )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L667) **call_expression** `strTEXT.c_str()`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L668) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_F2, strTEXT.c_str() )`
- [L668](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L668) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnBnClickedButtonClearF2 — [L671–682](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L671-L682)

`void CPageEdit1::OnBnClickedButtonClearF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L673](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L673) **init_declarator** `strTEXT = "<string>"`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L674) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_BRAWLER_F2, strTEXT.c_str() )`
- [L674](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L674) **call_expression** `strTEXT.c_str()`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L675) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SWORDSMAN_F2, strTEXT.c_str() )`
- [L675](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L675) **call_expression** `strTEXT.c_str()`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L676) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ARCHER_F2, strTEXT.c_str() )`
- [L676](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L676) **call_expression** `strTEXT.c_str()`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L677) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_SHAMAN_F2, strTEXT.c_str() )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L677) **call_expression** `strTEXT.c_str()`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L678) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_EXTREME_F2, strTEXT.c_str() )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L678) **call_expression** `strTEXT.c_str()`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L679) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_GUNNER_F2, strTEXT.c_str() )`
- [L679](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L679) **call_expression** `strTEXT.c_str()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L680) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_ASSASSIN_F2, strTEXT.c_str() )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L680) **call_expression** `strTEXT.c_str()`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L681) **call_expression** `SetWin_Text( this, IDC_EDIT_WEAR_TRICKER_F2, strTEXT.c_str() )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L681) **call_expression** `strTEXT.c_str()`


### CPageEdit1::OnCbnSelchangeComboVehicle — [L684–687](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L684-L687)

`void CPageEdit1::OnCbnSelchangeComboVehicle()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L686) **call_expression** `InitVehicleTypes()`


### CPageEdit1::OnBnClickedButtonAssassinM — [L689–692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L689-L692)

`void CPageEdit1::OnBnClickedButtonAssassinM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L691) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ASSASSIN_M )`


### CPageEdit1::OnBnClickedButtonAssassinF — [L694–697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L694-L697)

`void CPageEdit1::OnBnClickedButtonAssassinF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L696](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L696) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ASSASSIN_F )`


### CPageEdit1::OnBnClickedButtonTrickerM — [L699–702](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L699-L702)

`void CPageEdit1::OnBnClickedButtonTrickerM()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L701](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L701) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_TRICKER_M )`


### CPageEdit1::OnBnClickedButtonTrickerF — [L704–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L704-L707)

`void CPageEdit1::OnBnClickedButtonTrickerF()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L706) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_TRICKER_F )`


### CPageEdit1::OnBnClickedButtonAssassinM2 — [L709–712](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L709-L712)

`void CPageEdit1::OnBnClickedButtonAssassinM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L711](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L711) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ASSASSIN_M2 )`


### CPageEdit1::OnBnClickedButtonAssassinF2 — [L714–717](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L714-L717)

`void CPageEdit1::OnBnClickedButtonAssassinF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L716](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L716) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_ASSASSIN_F2 )`


### CPageEdit1::OnBnClickedButtonTrickerM2 — [L719–722](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L719-L722)

`void CPageEdit1::OnBnClickedButtonTrickerM2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L721](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L721) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_TRICKER_M2 )`


### CPageEdit1::OnBnClickedButtonTrickerF2 — [L724–727](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L724-L727)

`void CPageEdit1::OnBnClickedButtonTrickerF2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L726](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L726) **call_expression** `LoadWearingfile(IDC_EDIT_WEAR_TRICKER_F2 )`


### CPageEdit1::OnBnClickedButtonVehicleDefaultColor1 — [L729–744](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L729-L744)

`void CPageEdit1::OnBnClickedButtonVehicleDefaultColor1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L732) **call_expression** `GetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_1 )`
- [L732](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L732) **init_declarator** `wColor = GetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_1 )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L733) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L733](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L733) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L739) **binary_expression** `dlg.DoModal () == IDOK`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L739) **call_expression** `dlg.DoModal ()`
- [L739](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L739) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L741) **call_expression** `dlg.GetColor()`
- [L741](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L741) **init_declarator** `crNewColor = dlg.GetColor()`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L742) **call_expression** `SetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_1, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L742) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L742](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L742) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


### CPageEdit1::OnBnClickedButtonVehicleDefaultColor2 — [L746–761](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L746-L761)

`void CPageEdit1::OnBnClickedButtonVehicleDefaultColor2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L749) **call_expression** `GetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_2 )`
- [L749](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L749) **init_declarator** `wColor = GetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_2 )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L750) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L750](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L750) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L756) **binary_expression** `dlg.DoModal () == IDOK`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L756) **call_expression** `dlg.DoModal ()`
- [L756](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L756) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L758) **call_expression** `dlg.GetColor()`
- [L758](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L758) **init_declarator** `crNewColor = dlg.GetColor()`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L759) **call_expression** `SetWin_Num_int( this, IDC_EDIT_VEHICLE_COLOR_2, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L759) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L759](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L759) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


### CPageEdit1::OnBnClickedButtonItemDefaultColor1 — [L763–778](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L763-L778)

`void CPageEdit1::OnBnClickedButtonItemDefaultColor1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L766) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_1 )`
- [L766](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L766) **init_declarator** `wColor = GetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_1 )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L767) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L767](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L767) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L773) **binary_expression** `dlg.DoModal () == IDOK`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L773) **call_expression** `dlg.DoModal ()`
- [L773](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L773) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L775) **call_expression** `dlg.GetColor()`
- [L775](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L775) **init_declarator** `crNewColor = dlg.GetColor()`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L776) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_1, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L776) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L776](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L776) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


### CPageEdit1::OnBnClickedButtonItemDefaultColor2 — [L780–795](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L780-L795)

`void CPageEdit1::OnBnClickedButtonItemDefaultColor2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L783) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_2 )`
- [L783](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L783) **init_declarator** `wColor = GetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_2 )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L784) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L784](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L784) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L790) **binary_expression** `dlg.DoModal () == IDOK`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L790) **call_expression** `dlg.DoModal ()`
- [L790](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L790) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L792) **call_expression** `dlg.GetColor()`
- [L792](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L792) **init_declarator** `crNewColor = dlg.GetColor()`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L793) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ITEM_COLOR_2, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L793) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L793](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L793) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


## Global, member initializer and inline expression evidence
- [L24](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L24) **call_expression** `IMPLEMENT_DYNAMIC(CPageEdit1, CPropertyPage)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L50) **call_expression** `BEGIN_MESSAGE_MAP(CPageEdit1, CPropertyPage)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_SAVE, OnBnClickedButtonPageSave)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_CANCEL, OnBnClickedButtonPageCancel)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L53) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_NEXT, OnBnClickedButtonPageNext)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL_MALE, OnBnClickedButtonAllMale)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL_FEMALE, OnBnClickedButtonAllFemale)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ALL, OnBnClickedButtonAll)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NOTHING, OnBnClickedButtonNothing)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY_M, OnBnClickedButtonApplyM)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLEAR_M, OnBnClickedButtonClearM)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY_F, OnBnClickedButtonApplyF)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLEAR_F, OnBnClickedButtonClearF)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BRAWLER_M, OnBnClickedButtonBrawlerM)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BRAWLER_F, OnBnClickedButtonBrawlerF)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SWORDSMAN_M, OnBnClickedButtonSwordsmanM)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SWORDSMAN_F, OnBnClickedButtonSwordsmanF)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ARCHER_M, OnBnClickedButtonArcherM)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ARCHER_F, OnBnClickedButtonArcherF)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAMAN_M, OnBnClickedButtonShamanM)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAMAN_F, OnBnClickedButtonShamanF)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EXTREME_M, OnBnClickedButtonExtremeM)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EXTREME_F, OnBnClickedButtonExtremeF)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SELFBODY, OnBnClickedButtonSelfbody)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TARGET_BODY, OnBnClickedButtonTargetBody)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PARTNEREFFECT, OnBnClickedButtonPartnereffect)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PETWEAR, OnBnClickedButtonPetwear)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RANDOMOPTION, OnBnClickedButtonRandomoption)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAPEINVEN, OnBnClickedButtonShapeinven)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAPEFIELD, OnBnClickedButtonShapefield)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L79) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_ITEMTYPE, OnCbnSelchangeComboItemtype)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L80) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PET_CROW_ADD, OnBnClickedButtonPetCrowAdd)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L81) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SKILL_SCROLL_ADD, OnBnClickedButtonSkillScrollAdd)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L82) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SPECMAP_ADD, OnBnClickedButtonSpecmapAdd)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L83) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_NPCREC_ADD, OnBnClickedButtonNpcrecAdd)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L84) **call_expression** `ON_EN_CHANGE(IDC_EDIT_PET_MID, OnEnChangeEditPetMid)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L85) **call_expression** `ON_EN_CHANGE(IDC_EDIT_PET_SID, OnEnChangeEditPetSid)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L86) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SKILL_MID, OnEnChangeEditSkillMid)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L87) **call_expression** `ON_EN_CHANGE(IDC_EDIT_SKILL_SID, OnEnChangeEditSkillSid)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L88) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MAP_MID2, OnEnChangeEditMapMid2)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L89) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MAP_SID2, OnEnChangeEditMapSid2)`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L90) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MAP_MID, OnEnChangeEditMapMid)`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L91) **call_expression** `ON_EN_CHANGE(IDC_EDIT_MAP_SID, OnEnChangeEditMapSid)`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L92) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_GUNNER_M, OnBnClickedButtonGunnerM)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L93) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_GUNNER_F, OnBnClickedButtonGunnerF)`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L94) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BRAWLER_M2, OnBnClickedButtonBrawlerM2)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L95) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BRAWLER_F2, OnBnClickedButtonBrawlerF2)`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L96) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SWORDSMAN_M2, OnBnClickedButtonSwordsmanM2)`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L97) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SWORDSMAN_F2, OnBnClickedButtonSwordsmanF2)`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L98) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ARCHER_M2, OnBnClickedButtonArcherM2)`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L99) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ARCHER_F2, OnBnClickedButtonArcherF2)`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L100) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAMAN_M2, OnBnClickedButtonShamanM2)`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L101) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SHAMAN_F2, OnBnClickedButtonShamanF2)`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L102) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EXTREME_M2, OnBnClickedButtonExtremeM2)`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L103) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_EXTREME_F2, OnBnClickedButtonExtremeF2)`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L104) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_GUNNER_M2, OnBnClickedButtonGunnerM2)`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L105) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_GUNNER_F2, OnBnClickedButtonGunnerF2)`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L106) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY_M2, OnBnClickedButtonApplyM2)`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L107) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLEAR_M2, OnBnClickedButtonClearM2)`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L108) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_APPLY_F2, OnBnClickedButtonApplyF2)`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L109) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLEAR_F2, OnBnClickedButtonClearF2)`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L110) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_VEHICLE, OnCbnSelchangeComboVehicle)`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L111) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ASSASSIN_M, OnBnClickedButtonAssassinM)`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L112) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ASSASSIN_F, OnBnClickedButtonAssassinF)`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L113) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TRICKER_M, OnBnClickedButtonTrickerM)`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L114) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TRICKER_F, OnBnClickedButtonTrickerF)`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L115) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ASSASSIN_M2, OnBnClickedButtonAssassinM2)`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L116) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ASSASSIN_F2, OnBnClickedButtonAssassinF2)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L117) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TRICKER_M2, OnBnClickedButtonTrickerM2)`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L118) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TRICKER_F2, OnBnClickedButtonTrickerF2)`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L119) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_VEHICLE_DEFAULT_COLOR_1, OnBnClickedButtonVehicleDefaultColor1)`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L120) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_VEHICLE_DEFAULT_COLOR_2, OnBnClickedButtonVehicleDefaultColor2)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L121) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_DEFAULT_COLOR_1, OnBnClickedButtonItemDefaultColor1)`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L122) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ITEM_DEFAULT_COLOR_2, OnBnClickedButtonItemDefaultColor2)`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L123) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`ActivePageEdit2`](../../symbols/cf.md#sym-cfdf3ed63b73faaf44465db90b0029316554ba8d): [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L199)
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L177), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L184)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L50)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L130)
- [`CheckNpcRecCrow`](../../symbols/74.md#sym-74f33fb263df9face52074c0a850d246bda7aad8): [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L496), [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L503), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L508)
- [`CheckPetCrow`](../../symbols/e7.md#sym-e7c14e685cdb0d40437ca2381f20db8fd764bb61): [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L419), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L426), [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L431)
- [`CheckSkillScroll`](../../symbols/5f.md#sym-5ffdee46136f4fc0662fe3bd020a139ec8184b37): [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L458), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L465), [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L470)
- [`CheckSpecMap`](../../symbols/bc.md#sym-bcfa6bad22b34dc0eb1ef622ef1b1c38870f5f2f): [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L535), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L554), [L559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L559)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L133)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L32)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L136), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L150)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L165), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit1.cpp#L189)
