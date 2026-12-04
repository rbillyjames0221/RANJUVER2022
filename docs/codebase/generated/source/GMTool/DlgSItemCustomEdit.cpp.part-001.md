# RanSource/GMTool/DlgSItemCustomEdit.cpp — part 1

[Back to file index](DlgSItemCustomEdit.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L6) `DlgSItemCustomEdit.h` — relative-exact: [RanSource/GMTool/DlgSItemCustomEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L9) `HLibTimeFunctions.h` — basename-candidate: [RanSource/Lib_Helper/HLibTimeFunctions.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibTimeFunctions.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L10) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L11) `GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L12) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L13) `Logic/GMToolData.h` — relative-exact: [RanSource/GMTool/Logic/GMToolData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L14) `Logic/GMToolPresetItem.h` — relative-exact: [RanSource/GMTool/Logic/GMToolPresetItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetItem.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L15) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L16) `Logic/GMToolConfig.h` — relative-exact: [RanSource/GMTool/Logic/GMToolConfig.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolConfig.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L17) `DlgItem.h` — relative-exact: [RanSource/GMTool/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgItem.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L19) `DlgDatetime.h` — relative-exact: [RanSource/GMTool/DlgDatetime.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgDatetime.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L20) `.\dlgsitemcustomedit.h` — relative-casefold: [RanSource/GMTool/DlgSItemCustomEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.h)
- [L21](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L21) `SelColorDlg.h` — relative-exact: [RanSource/GMTool/SelColorDlg.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/SelColorDlg.h)
- [L23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L23) `HLibColorValue.h` — basename-candidate: [RanSource/Lib_Helper/HLibColorValue.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibColorValue.h)


## Function list
- [L29–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L29-L39) `CDlgSItemCustomEdit::CDlgSItemCustomEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgSItemCustomEdit::IDD, pParent) , m_emEditType(EMITEMEDIT_TYPE_SIZE) , m_wPutOnSlot(SLOT_NSIZE) , m_nInvenPosX(-1) , m_nInvenPosY(-1) , m_pItemCustom(NULL) , m_tDisguiseDate(0)` → [`CDlgSItemCustomEdit`](../../symbols/dd.md#sym-ddb09f38531b25a0f6656c40686ecaa05795818d)
- [L41–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L41-L57) `CDlgSItemCustomEdit::CDlgSItemCustomEdit( SITEMCUSTOM* pITEMCUSTOM, EMITEMEDIT_TYPE emEDIT, WORD wSLOT, int nPOSX, int nPOSY, CWnd* pParent /*= NULL*/) : CDialog(CDlgSItemCustomEdit::IDD, pParent) , m_emEditType(emEDIT) , m_wPutOnSlot(wSLOT) , m_nInvenPosX(nPOSX) , m_nInvenPosY(nPOSY) , m_pItemCustom(pITEMCUSTOM) , m_tDisguiseDate(0)` → [`CDlgSItemCustomEdit`](../../symbols/dd.md#sym-ddb09f38531b25a0f6656c40686ecaa05795818d)
- [L59–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L59-L61) `CDlgSItemCustomEdit::~CDlgSItemCustomEdit()` → [`~CDlgSItemCustomEdit`](../../symbols/3f.md#sym-3f9f793c8ee5dc2b86e43feb7cf22d62b305e428)
- [L63–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L63-L67) `void CDlgSItemCustomEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L92–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L92-L143) `BOOL CDlgSItemCustomEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L145–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L145-L182) `void CDlgSItemCustomEdit::DataDefault()` → [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501)
- [L184–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L184-L247) `void CDlgSItemCustomEdit::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L249–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L249-L453) `BOOL CDlgSItemCustomEdit::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L455–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L455-L469) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonItemid()` → [`OnBnClickedSitemcustomEditButtonItemid`](../../symbols/d5.md#sym-d51ffc4e325060de32b1d6c0588d52a1f1e9acd4)
- [L471–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L471-L485) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisId()` → [`OnBnClickedSitemcustomEditButtonDisId`](../../symbols/e5.md#sym-e5b50cbf7a1abb938391d8dc421030b27ed4f387)
- [L487–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L487-L520) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDate()` → [`OnBnClickedSitemcustomEditButtonDisDate`](../../symbols/5e.md#sym-5ee16d7e7c69058a17a501be840a0e771c777b7e)
- [L522–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L522-L526) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisRemove()` → [`OnBnClickedSitemcustomEditButtonDisRemove`](../../symbols/b9.md#sym-b98ffa7ba42329625b18125c6f981f0cde23b5aa)
- [L528–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L528-L561) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDefault()` → [`OnBnClickedSitemcustomEditButtonDisDefault`](../../symbols/c4.md#sym-c43b8de1ab7364758d0ccf7ba93ba71cbb6d75bf)
- [L563–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L563-L594) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonPreset()` → [`OnBnClickedSitemcustomEditButtonPreset`](../../symbols/c5.md#sym-c50cbc5033f37ff8527f0d33a8c17701502ec560)
- [L596–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L596-L601) `void CDlgSItemCustomEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L603–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L603-L606) `void CDlgSItemCustomEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)
- [L608–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L608-L614) `void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemMid()` → [`OnEnChangeSitemcustomEditEditItemMid`](../../symbols/1c.md#sym-1c31c3de05b8b8f0510fb38f80b410f0d6428e0a)
- [L616–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L616-L622) `void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemSid()` → [`OnEnChangeSitemcustomEditEditItemSid`](../../symbols/91.md#sym-91220b30cc0170ef7694a5a0e49777b8ac0562bb)
- [L624–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L624-L630) `void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisMid()` → [`OnEnChangeSitemcustomEditEditDisMid`](../../symbols/13.md#sym-13e4dbe1189ed84efa1a284e98d4a66240d2d79e)
- [L632–638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L632-L638) `void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisSid()` → [`OnEnChangeSitemcustomEditEditDisSid`](../../symbols/00.md#sym-00687055d9480d52f3847211db48b634ecd90347)
- [L640–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L640-L655) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor1()` → [`OnBnClickedSitemcustomEditButtonColor1`](../../symbols/e7.md#sym-e7201c1a81d2842953efb5988ba09619bae19367)
- [L657–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L657-L672) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor2()` → [`OnBnClickedSitemcustomEditButtonColor2`](../../symbols/88.md#sym-883f04606e742e1819a523d93595517e5075a2b4)
- [L674–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L674-L686) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefault()` → [`OnBnClickedSitemcustomEditButtonColorDefault`](../../symbols/b9.md#sym-b923d3025f7efa45ac2009376fa1332bc2f7ad6d)
- [L688–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L688-L700) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultCostume()` → [`OnBnClickedSitemcustomEditButtonColorDefaultCostume`](../../symbols/70.md#sym-70faf6367f818212d46831ac426c5e3fead5b90c)
- [L702–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L702-L707) `void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultReset()` → [`OnBnClickedSitemcustomEditButtonColorDefaultReset`](../../symbols/1b.md#sym-1b321208a9f82d51cd21964322c5ae96d3a03079)


### CDlgSItemCustomEdit::CDlgSItemCustomEdit — [L29–39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L29-L39)

`CDlgSItemCustomEdit::CDlgSItemCustomEdit(CWnd* pParent /*=NULL*/) : CDialog(CDlgSItemCustomEdit::IDD, pParent) , m_emEditType(EMITEMEDIT_TYPE_SIZE) , m_wPutOnSlot(SLOT_NSIZE) , m_nInvenPosX(-1) , m_nInvenPosY(-1) , m_pItemCustom(NULL) , m_tDisguiseDate(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDlgSItemCustomEdit::CDlgSItemCustomEdit — [L41–57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L41-L57)

`CDlgSItemCustomEdit::CDlgSItemCustomEdit( SITEMCUSTOM* pITEMCUSTOM, EMITEMEDIT_TYPE emEDIT, WORD wSLOT, int nPOSX, int nPOSY, CWnd* pParent /*= NULL*/) : CDialog(CDlgSItemCustomEdit::IDD, pParent) , m_emEditType(emEDIT) , m_wPutOnSlot(wSLOT) , m_nInvenPosX(nPOSX) , m_nInvenPosY(nPOSY) , m_pItemCustom(pITEMCUSTOM) , m_tDisguiseDate(0)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDlgSItemCustomEdit::~CDlgSItemCustomEdit — [L59–61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L59-L61)

`CDlgSItemCustomEdit::~CDlgSItemCustomEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.


### CDlgSItemCustomEdit::DoDataExchange — [L63–67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L63-L67)

`void CDlgSItemCustomEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L65) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L66) **call_expression** `DDX_Control(pDX, IDC_SITEMCUSTOM_EDIT_COMBO_PRESET, m_cPreset )`


### CDlgSItemCustomEdit::OnInitDialog — [L92–143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L92-L143)

`BOOL CDlgSItemCustomEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L94) **call_expression** `CDialog::OnInitDialog()`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L96) **init_declarator** `strWindowText("<string>")`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L97) **switch_statement** `switch( m_emEditType )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L99) **case_statement** `case EMITEMEDIT_TYPE_INVEN_ITEM_EDIT`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L100) **call_expression** `strWindowText.Format( "<string>", m_nInvenPosX, m_nInvenPosY )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L101) **break_statement** `break;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L102) **case_statement** `case EMITEMEDIT_TYPE_PUTON_CHAR`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L103) **call_expression** `COMMENT::ITEMSLOT_CHAR[m_wPutOnSlot].c_str()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L103) **call_expression** `strWindowText.Format( "<string>", m_wPutOnSlot, COMMENT::ITEMSLOT_CHAR[m_wPutOnSlot].c_str() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L104) **break_statement** `break;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L105) **case_statement** `case EMITEMEDIT_TYPE_PUTON_PET`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L106) **call_expression** `COMMENT::ITEMSLOT_PET[m_wPutOnSlot].c_str()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L106) **call_expression** `strWindowText.Format( "<string>", m_wPutOnSlot, COMMENT::ITEMSLOT_PET[m_wPutOnSlot].c_str() )`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L107) **break_statement** `break;`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L108) **case_statement** `case EMITEMEDIT_TYPE_PUTON_VEHICLE`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L109) **call_expression** `COMMENT::ITEMSLOT_VEHICLE[m_wPutOnSlot].c_str()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L109) **call_expression** `strWindowText.Format( "<string>", m_wPutOnSlot, COMMENT::ITEMSLOT_VEHICLE[m_wPutOnSlot].c_str() )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L110) **break_statement** `break;`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L113) **call_expression** `SetWindowText( strWindowText.GetString() )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L113) **call_expression** `strWindowText.GetString()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L115) **call_expression** `CGMToolPresetItem::GetInstance()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L115) **init_declarator** `mapPreset = CGMToolPresetItem::GetInstance().m_MapPresetItem`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L116) **call_expression** `mapPreset.begin()`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L116) **init_declarator** `iter_start = mapPreset.begin()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **binary_expression** `iter_start != mapPreset.end()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **call_expression** `mapPreset.end()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **for_statement** `for( int i=0; iter_start != mapPreset.end(); ++iter_start, ++i )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **init_declarator** `i=0`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **update_expression** `++i`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L117) **update_expression** `++iter_start`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L118) **init_declarator** `sPRESET = (*iter_start).second`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L119) **call_expression** `m_cPreset.InsertString( i, sPRESET.strNAME.c_str() )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L119) **call_expression** `sPRESET.strNAME.c_str()`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L120) **call_expression** `m_cPreset.SetItemData( i, sPRESET.wID )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L122) **binary_expression** `m_cPreset.GetCount() > 0`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L122) **call_expression** `m_cPreset.GetCount()`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L122) **if_statement** `if ( m_cPreset.GetCount() > 0 )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L123) **call_expression** `m_cPreset.SetCurSel(0)`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L127) **binary_expression** `i<EMR_OPT_SIZE`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L127) **for_statement** `for( int i=0; i<EMR_OPT_SIZE; ++i )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L127) **init_declarator** `i=0`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L127) **update_expression** `++i`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L130) **call_expression** `COMMENT::ITEM_RANDOM_OPT[i].c_str()`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L130) **call_expression** `strTemp.Format( "<string>", i, COMMENT::ITEM_RANDOM_OPT[i].c_str() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L131) **assignment_expression** `strRV[i] += strTemp.GetString()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L131) **call_expression** `strTemp.GetString()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L134) **call_expression** `SetWin_Combo_Init( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_1, strRV, EMR_OPT_SIZE )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L135) **call_expression** `SetWin_Combo_Init( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_2, strRV, EMR_OPT_SIZE )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L136) **call_expression** `SetWin_Combo_Init( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_3, strRV, EMR_OPT_SIZE )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L137) **call_expression** `SetWin_Combo_Init( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_4, strRV, EMR_OPT_SIZE )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L139) **call_expression** `DataDefault()`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L140) **call_expression** `DataShow()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L142) **return_statement** `return TRUE;`


### CDlgSItemCustomEdit::DataDefault — [L145–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L145-L182)

`void CDlgSItemCustomEdit::DataDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L147) **call_expression** `NATIVEID_NULL()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L147) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, NATIVEID_NULL().wMainID )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L148) **call_expression** `NATIVEID_NULL()`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L148) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, NATIVEID_NULL().wSubID )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L149) **call_expression** `NATIVEID_NULL()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L149) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, NATIVEID_NULL().wMainID )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L150) **call_expression** `NATIVEID_NULL()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L150) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, NATIVEID_NULL().wSubID )`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L151) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_DATE, "<string>" )`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L153) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE, 0 )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L154) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE, 0 )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L155) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE, 0 )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L156) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE, 0 )`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L157) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC, 0 )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L158) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON, 0 )`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L159) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT, 0 )`
- [L161](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L161) **call_expression** `SetWin_Check( this, IDC_SITEMCUSTOM_EDIT_CHECK_NONDROP, FALSE )`
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L162) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL, 1 )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L164) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_1, 0 )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L165) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_2, 0 )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L166) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_3, 0 )`
- [L167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L167) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_4, 0 )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L169) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_FIELD_NUM, 0 )`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L170) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_CHANNEL_NUM, 0 )`
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L171) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_PET_ID, 0 )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L172) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_VEHICLE_ID, 0 )`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L173) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_GEN_NUM, 0 )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L174) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_GEN_TYPE, "<string>" )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L175) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_BORN_DATE, "<string>" )`
- [L177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L177) **assignment_expression** `m_tDisguiseDate = 0`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L180) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, 1 )`
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L181) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, 1 )`


### CDlgSItemCustomEdit::DataShow — [L184–247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L184-L247)

`void CDlgSItemCustomEdit::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L186) **if_statement** `if ( !m_pItemCustom )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L186) **unary_expression** `!m_pItemCustom`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L187) **return_statement** `return;`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L190) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, m_pItemCustom->sNativeID.wMainID )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L191) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, m_pItemCustom->sNativeID.wSubID )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L192) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, m_pItemCustom->nidDISGUISE.wMainID )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L193) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, m_pItemCustom->nidDISGUISE.wSubID )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L194) **assignment_expression** `m_tDisguiseDate = m_pItemCustom->tDISGUISE`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L195) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_DATE, _HLIB::cstring_timet12( m_tDisguiseDate ).GetString() )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L195) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L195) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate ).GetString()`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L197) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE, m_pItemCustom->cDAMAGE )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L198) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE, m_pItemCustom->cDEFENSE )`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L199) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE, m_pItemCustom->cRESIST_FIRE )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L200) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE, m_pItemCustom->cRESIST_ICE )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L201) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC, m_pItemCustom->cRESIST_ELEC )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L202) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON, m_pItemCustom->cRESIST_POISON )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L203) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT, m_pItemCustom->cRESIST_SPIRIT )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L205) **call_expression** `SetWin_Check( this, IDC_SITEMCUSTOM_EDIT_CHECK_NONDROP, m_pItemCustom->IsGM_GENITEM() )`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L205) **call_expression** `m_pItemCustom->IsGM_GENITEM()`
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L206) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL, m_pItemCustom->wTurnNum )`
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L208) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_1, m_pItemCustom->cOptTYPE1 )`
- [L209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L209) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_2, m_pItemCustom->cOptTYPE2 )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L210) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_3, m_pItemCustom->cOptTYPE3 )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L211) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_4, m_pItemCustom->cOptTYPE4 )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L213) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_1, m_pItemCustom->nOptVALUE1 )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L214) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_2, m_pItemCustom->nOptVALUE2 )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L215) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_3, m_pItemCustom->nOptVALUE3 )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L216) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_4, m_pItemCustom->nOptVALUE4 )`
- [L218–233](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L218-L233) **init_declarator** `strGEN[13] = { "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", "<string>", }`
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L235) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_FIELD_NUM, m_pItemCustom->cFieldID )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L236) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_CHANNEL_NUM, m_pItemCustom->cChnID )`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L237) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_PET_ID, m_pItemCustom->dwPetID )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L238) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_VEHICLE_ID, m_pItemCustom->dwVehicleID )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L239) **call_expression** `SetWin_Num_LONGLONG( this, IDC_SITEMCUSTOM_EDIT_EDIT_GEN_NUM, m_pItemCustom->lnGenNum )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L241) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_GEN_TYPE, strGEN[m_pItemCustom->cGenType].c_str() )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L241) **call_expression** `strGEN[m_pItemCustom->cGenType].c_str()`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L242) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_BORN_DATE, _HLIB::cstring_timet12( m_pItemCustom->tBORNTIME ).GetString() )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L242) **call_expression** `_HLIB::cstring_timet12( m_pItemCustom->tBORNTIME )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L242) **call_expression** `_HLIB::cstring_timet12( m_pItemCustom->tBORNTIME ).GetString()`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L245) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, m_pItemCustom->wColor1 )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L246) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, m_pItemCustom->wColor2 )`


### CDlgSItemCustomEdit::DataSave — [L249–453](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L249-L453)

`BOOL CDlgSItemCustomEdit::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L251) **if_statement** `if ( !m_pItemCustom )`
- [L251](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L251) **unary_expression** `!m_pItemCustom`
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L252) **return_statement** `return FALSE;`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L255) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L255) **init_declarator** `nMID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L256) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L256) **init_declarator** `nSID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L257) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L257) **init_declarator** `nDIS_MID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L258) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L258) **init_declarator** `nDIS_SID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L260) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE )`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L260) **init_declarator** `nDamage = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L261) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L261) **init_declarator** `nDefense = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L262) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L262) **init_declarator** `nResFire = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L263) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L263) **init_declarator** `nResIce = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L264) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L264) **init_declarator** `nResElectric = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L265) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L265) **init_declarator** `nResPoison = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L266) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L266) **init_declarator** `nResSpirit = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L268) **call_expression** `GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_1 )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L268) **init_declarator** `nOptionType1 = GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_1 )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L269) **call_expression** `GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_2 )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L269) **init_declarator** `nOptionType2 = GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_2 )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L270) **call_expression** `GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_3 )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L270) **init_declarator** `nOptionType3 = GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_3 )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L271) **call_expression** `GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_4 )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L271) **init_declarator** `nOptionType4 = GetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_4 )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L273) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_1 )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L273) **init_declarator** `nOptionVal1 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_1 )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L274) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_2 )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L274) **init_declarator** `nOptionVal2 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_2 )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L275) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_3 )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L275) **init_declarator** `nOptionVal3 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_3 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L276) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_4 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L276) **init_declarator** `nOptionVal4 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_4 )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L278) **call_expression** `GetWin_Check( this, IDC_SITEMCUSTOM_EDIT_CHECK_NONDROP )`
- [L278](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L278) **init_declarator** `bNonDrop = GetWin_Check( this, IDC_SITEMCUSTOM_EDIT_CHECK_NONDROP )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L279) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL )`
- [L279](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L279) **init_declarator** `nTurnNum = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L282) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1 )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L282) **init_declarator** `wColor1 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1 )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L283) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2 )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L283) **init_declarator** `wColor2 = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2 )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L285) **call_expression** `GLItemMan::GetInstance()`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L285) **call_expression** `GLItemMan::GetInstance().GetItem( nMID, nSID )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L285) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( nMID, nSID )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L286) **if_statement** `if ( !pItem )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L286) **unary_expression** `!pItem`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L287) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", nMID, nSID )`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L287) **call_expression** `GetSafeHwnd()`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L288) **return_statement** `return FALSE;`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L291) **call_expression** `GLItemMan::GetInstance()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L291) **call_expression** `GLItemMan::GetInstance().GetItem( nDIS_MID, nDIS_SID )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L291) **init_declarator** `* pItemDIS = GLItemMan::GetInstance().GetItem( nDIS_MID, nDIS_SID )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L292) **binary_expression** `pItemDIS && !pItemDIS->sBasicOp.IsDISGUISE()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L292) **call_expression** `pItemDIS->sBasicOp.IsDISGUISE()`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L292) **if_statement** `if ( pItemDIS && !pItemDIS->sBasicOp.IsDISGUISE() )`
- [L292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L292) **unary_expression** `!pItemDIS->sBasicOp.IsDISGUISE()`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L293) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L293) **call_expression** `GetSafeHwnd()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L294) **return_statement** `return FALSE;`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **binary_expression** `!pItemDIS && SNATIVEID( nDIS_MID, nDIS_SID ) != NATIVEID_NULL()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **binary_expression** `SNATIVEID( nDIS_MID, nDIS_SID ) != NATIVEID_NULL()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **call_expression** `NATIVEID_NULL()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **call_expression** `SNATIVEID( nDIS_MID, nDIS_SID )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **if_statement** `if ( !pItemDIS && SNATIVEID( nDIS_MID, nDIS_SID ) != NATIVEID_NULL() )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L297) **unary_expression** `!pItemDIS`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L298) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", nDIS_MID, nDIS_SID )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L298) **call_expression** `GetSafeHwnd()`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L299) **return_statement** `return FALSE;`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L302) **binary_expression** `pItemDIS && pItemDIS->IsTIMELMT()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L302) **call_expression** `pItemDIS->IsTIMELMT()`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L302) **if_statement** `if ( pItemDIS && pItemDIS->IsTIMELMT() )`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L303) **binary_expression** `m_tDisguiseDate <= CTime::GetCurrentTime().GetTime()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L303) **call_expression** `CTime::GetCurrentTime()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L303) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L303) **if_statement** `if ( m_tDisguiseDate <= CTime::GetCurrentTime().GetTime() )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L304) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L304) **call_expression** `GetSafeHwnd()`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L305) **return_statement** `return FALSE;`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **binary_expression** `!pItemDIS \|\| ( pItemDIS && !pItemDIS->IsTIMELMT() )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **binary_expression** `pItemDIS && !pItemDIS->IsTIMELMT()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **call_expression** `pItemDIS->IsTIMELMT()`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **if_statement** `if ( !pItemDIS \|\| ( pItemDIS && !pItemDIS->IsTIMELMT() ) )`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **unary_expression** `!pItemDIS`
- [L309](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L309) **unary_expression** `!pItemDIS->IsTIMELMT()`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L310) **assignment_expression** `m_tDisguiseDate = 0`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L314) **binary_expression** `nDamage < 0`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L314) **binary_expression** `nDamage < 0 \|\| nDamage >= UCHAR_MAX`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L314) **binary_expression** `nDamage >= UCHAR_MAX`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L314) **if_statement** `if ( nDamage < 0 \|\| nDamage >= UCHAR_MAX )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L315) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L315) **call_expression** `GetSafeHwnd()`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L316) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE)`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L316) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE))`
- [L317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L317) **return_statement** `return FALSE;`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L320) **binary_expression** `nDefense < 0`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L320) **binary_expression** `nDefense < 0 \|\| nDefense >= UCHAR_MAX`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L320) **binary_expression** `nDefense >= UCHAR_MAX`
- [L320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L320) **if_statement** `if ( nDefense < 0 \|\| nDefense >= UCHAR_MAX )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L321) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L321) **call_expression** `GetSafeHwnd()`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L322) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE)`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L322) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE))`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L323) **return_statement** `return FALSE;`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L326) **binary_expression** `nResFire < 0`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L326) **binary_expression** `nResFire < 0 \|\| nResFire >= UCHAR_MAX`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L326) **binary_expression** `nResFire >= UCHAR_MAX`
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L326) **if_statement** `if ( nResFire < 0 \|\| nResFire >= UCHAR_MAX )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L327) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L327) **call_expression** `GetSafeHwnd()`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L328) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE)`
- [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L328) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE))`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L329) **return_statement** `return FALSE;`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L332) **binary_expression** `nResIce < 0`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L332) **binary_expression** `nResIce < 0 \|\| nResIce >= UCHAR_MAX`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L332) **binary_expression** `nResIce >= UCHAR_MAX`
- [L332](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L332) **if_statement** `if ( nResIce < 0 \|\| nResIce >= UCHAR_MAX )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L333) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L333) **call_expression** `GetSafeHwnd()`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L334) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE)`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L334) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE))`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L335) **return_statement** `return FALSE;`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L338) **binary_expression** `nResElectric < 0`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L338) **binary_expression** `nResElectric < 0 \|\| nResElectric >= UCHAR_MAX`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L338) **binary_expression** `nResElectric >= UCHAR_MAX`
- [L338](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L338) **if_statement** `if ( nResElectric < 0 \|\| nResElectric >= UCHAR_MAX )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L339) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L339) **call_expression** `GetSafeHwnd()`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L340) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC)`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L340) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC))`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L341) **return_statement** `return FALSE;`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L344) **binary_expression** `nResPoison < 0`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L344) **binary_expression** `nResPoison < 0 \|\| nResPoison >= UCHAR_MAX`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L344) **binary_expression** `nResPoison >= UCHAR_MAX`
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L344) **if_statement** `if ( nResPoison < 0 \|\| nResPoison >= UCHAR_MAX )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L345) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L345) **call_expression** `GetSafeHwnd()`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L346) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON)`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L346) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON))`
- [L347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L347) **return_statement** `return FALSE;`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L350) **binary_expression** `nResSpirit < 0`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L350) **binary_expression** `nResSpirit < 0 \|\| nResSpirit >= UCHAR_MAX`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L350) **binary_expression** `nResSpirit >= UCHAR_MAX`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L350) **if_statement** `if ( nResSpirit < 0 \|\| nResSpirit >= UCHAR_MAX )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L351) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L351) **call_expression** `GetSafeHwnd()`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L352) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT)`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L352) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT))`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L353) **return_statement** `return FALSE;`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L357) **binary_expression** `nOptionType1 < 0`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L357) **binary_expression** `nOptionType1 < 0 \|\| nOptionType1 >= EMR_OPT_SIZE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L357) **binary_expression** `nOptionType1 >= EMR_OPT_SIZE`
- [L357](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L357) **if_statement** `if ( nOptionType1 < 0 \|\| nOptionType1 >= EMR_OPT_SIZE )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L358) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L358) **call_expression** `GetSafeHwnd()`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L359) **return_statement** `return FALSE;`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L362) **binary_expression** `nOptionType2 < 0`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L362) **binary_expression** `nOptionType2 < 0 \|\| nOptionType2 >= EMR_OPT_SIZE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L362) **binary_expression** `nOptionType2 >= EMR_OPT_SIZE`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L362) **if_statement** `if ( nOptionType2 < 0 \|\| nOptionType2 >= EMR_OPT_SIZE )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L363) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L363](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L363) **call_expression** `GetSafeHwnd()`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L364) **return_statement** `return FALSE;`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L367) **binary_expression** `nOptionType3 < 0`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L367) **binary_expression** `nOptionType3 < 0 \|\| nOptionType3 >= EMR_OPT_SIZE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L367) **binary_expression** `nOptionType3 >= EMR_OPT_SIZE`
- [L367](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L367) **if_statement** `if ( nOptionType3 < 0 \|\| nOptionType3 >= EMR_OPT_SIZE )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L368) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L368) **call_expression** `GetSafeHwnd()`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L369) **return_statement** `return FALSE;`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L372) **binary_expression** `nOptionType4 < 0`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L372) **binary_expression** `nOptionType4 < 0 \|\| nOptionType4 >= EMR_OPT_SIZE`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L372) **binary_expression** `nOptionType4 >= EMR_OPT_SIZE`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L372) **if_statement** `if ( nOptionType4 < 0 \|\| nOptionType4 >= EMR_OPT_SIZE )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L373) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L373) **call_expression** `GetSafeHwnd()`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L374) **return_statement** `return FALSE;`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L377) **binary_expression** `nOptionVal1 <= SHRT_MIN`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L377) **binary_expression** `nOptionVal1 <= SHRT_MIN \|\| nOptionVal1 >= SHRT_MAX`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L377) **binary_expression** `nOptionVal1 >= SHRT_MAX`
- [L377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L377) **if_statement** `if ( nOptionVal1 <= SHRT_MIN \|\| nOptionVal1 >= SHRT_MAX )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L378) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L378) **call_expression** `GetSafeHwnd()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L379) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_1)`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L379) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_1))`
- [L380](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L380) **return_statement** `return FALSE;`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L383) **binary_expression** `nOptionVal2 <= SHRT_MIN`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L383) **binary_expression** `nOptionVal2 <= SHRT_MIN \|\| nOptionVal2 >= SHRT_MAX`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L383) **binary_expression** `nOptionVal2 >= SHRT_MAX`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L383) **if_statement** `if ( nOptionVal2 <= SHRT_MIN \|\| nOptionVal2 >= SHRT_MAX )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L384) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L384) **call_expression** `GetSafeHwnd()`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L385) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_2)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L385) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_2))`
- [L386](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L386) **return_statement** `return FALSE;`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L389) **binary_expression** `nOptionVal3 <= SHRT_MIN`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L389) **binary_expression** `nOptionVal3 <= SHRT_MIN \|\| nOptionVal3 >= SHRT_MAX`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L389) **binary_expression** `nOptionVal3 >= SHRT_MAX`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L389) **if_statement** `if ( nOptionVal3 <= SHRT_MIN \|\| nOptionVal3 >= SHRT_MAX )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L390) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L390) **call_expression** `GetSafeHwnd()`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L391) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_3)`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L391) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_3))`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L392) **return_statement** `return FALSE;`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L395) **binary_expression** `nOptionVal4 <= SHRT_MIN`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L395) **binary_expression** `nOptionVal4 <= SHRT_MIN \|\| nOptionVal4 >= SHRT_MAX`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L395) **binary_expression** `nOptionVal4 >= SHRT_MAX`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L395) **if_statement** `if ( nOptionVal4 <= SHRT_MIN \|\| nOptionVal4 >= SHRT_MAX )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L396) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L396](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L396) **call_expression** `GetSafeHwnd()`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L397) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_4)`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L397) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_RV_4))`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L398) **return_statement** `return FALSE;`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L401) **binary_expression** `nTurnNum < 0`
- [L401](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L401) **if_statement** `if ( nTurnNum < 0 )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L402) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L402](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L402) **call_expression** `GetSafeHwnd()`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L403) **call_expression** `GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL)`
- [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L403) **call_expression** `GotoDlgCtrl(GetDlgItem(IDC_SITEMCUSTOM_EDIT_EDIT_TOTAL))`
- [L404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L404) **return_statement** `return FALSE;`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L407) **assignment_expression** `m_pItemCustom->sNativeID.wMainID = (WORD)nMID`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L407) **cast_expression** `(WORD)nMID`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L408) **assignment_expression** `m_pItemCustom->sNativeID.wSubID = (WORD)nSID`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L408) **cast_expression** `(WORD)nSID`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L409) **assignment_expression** `m_pItemCustom->nidDISGUISE.wMainID = (WORD)nDIS_MID`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L409) **cast_expression** `(WORD)nDIS_MID`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L410) **assignment_expression** `m_pItemCustom->nidDISGUISE.wSubID = (WORD)nDIS_SID`
- [L410](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L410) **cast_expression** `(WORD)nDIS_SID`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L411) **assignment_expression** `m_pItemCustom->tDISGUISE = m_tDisguiseDate`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L413) **assignment_expression** `m_pItemCustom->cDAMAGE = (BYTE)nDamage`
- [L413](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L413) **cast_expression** `(BYTE)nDamage`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L414) **assignment_expression** `m_pItemCustom->cDEFENSE = (BYTE)nDefense`
- [L414](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L414) **cast_expression** `(BYTE)nDefense`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L415) **assignment_expression** `m_pItemCustom->cRESIST_FIRE = (BYTE)nResFire`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L415) **cast_expression** `(BYTE)nResFire`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L416) **assignment_expression** `m_pItemCustom->cRESIST_ICE = (BYTE)nResIce`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L416) **cast_expression** `(BYTE)nResIce`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L417) **assignment_expression** `m_pItemCustom->cRESIST_ELEC = (BYTE)nResElectric`
- [L417](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L417) **cast_expression** `(BYTE)nResElectric`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L418) **assignment_expression** `m_pItemCustom->cRESIST_POISON = (BYTE)nResPoison`
- [L418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L418) **cast_expression** `(BYTE)nResPoison`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L419) **assignment_expression** `m_pItemCustom->cRESIST_SPIRIT = (BYTE)nResSpirit`
- [L419](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L419) **cast_expression** `(BYTE)nResSpirit`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L421) **assignment_expression** `m_pItemCustom->cOptTYPE1 = (BYTE)nOptionType1`
- [L421](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L421) **cast_expression** `(BYTE)nOptionType1`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L422) **assignment_expression** `m_pItemCustom->cOptTYPE2 = (BYTE)nOptionType2`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L422) **cast_expression** `(BYTE)nOptionType2`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L423) **assignment_expression** `m_pItemCustom->cOptTYPE3 = (BYTE)nOptionType3`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L423) **cast_expression** `(BYTE)nOptionType3`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L424) **assignment_expression** `m_pItemCustom->cOptTYPE4 = (BYTE)nOptionType4`
- [L424](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L424) **cast_expression** `(BYTE)nOptionType4`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L426) **assignment_expression** `m_pItemCustom->nOptVALUE1 = (short)nOptionVal1`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L426) **cast_expression** `(short)nOptionVal1`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L427) **assignment_expression** `m_pItemCustom->nOptVALUE2 = (short)nOptionVal2`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L427) **cast_expression** `(short)nOptionVal2`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L428) **assignment_expression** `m_pItemCustom->nOptVALUE3 = (short)nOptionVal3`
- [L428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L428) **cast_expression** `(short)nOptionVal3`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L429) **assignment_expression** `m_pItemCustom->nOptVALUE4 = (short)nOptionVal4`
- [L429](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L429) **cast_expression** `(short)nOptionVal4`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L431) **assignment_expression** `m_pItemCustom->wTurnNum = (WORD)nTurnNum`
- [L431](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L431) **cast_expression** `(WORD)nTurnNum`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L432) **assignment_expression** `m_pItemCustom->tDISGUISE = m_tDisguiseDate`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L434) **binary_expression** `bNonDrop && !m_pItemCustom->IsGM_GENITEM()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L434) **call_expression** `m_pItemCustom->IsGM_GENITEM()`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L434) **if_statement** `if ( bNonDrop && !m_pItemCustom->IsGM_GENITEM() )`
- [L434](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L434) **unary_expression** `!m_pItemCustom->IsGM_GENITEM()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L435) **call_expression** `m_pItemCustom->SetGM_GEN( GMTOOL_CONFIG::m_dwLoginID )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L438) **binary_expression** `!bNonDrop && m_pItemCustom->IsGM_GENITEM()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L438) **call_expression** `m_pItemCustom->IsGM_GENITEM()`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L438) **if_statement** `if ( !bNonDrop && m_pItemCustom->IsGM_GENITEM() )`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L438) **unary_expression** `!bNonDrop`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L439) **assignment_expression** `m_pItemCustom->lnGenNum = 0`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L440) **assignment_expression** `m_pItemCustom->cFieldID = 0`
- [L441](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L441) **assignment_expression** `m_pItemCustom->cGenType = EMGEN_INIT`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L444) **binary_expression** `m_pItemCustom->tBORNTIME == 0`
- [L444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L444) **if_statement** `if ( m_pItemCustom->tBORNTIME == 0 )`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L445) **assignment_expression** `m_pItemCustom->tBORNTIME = CTime::GetCurrentTime().GetTime()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L445) **call_expression** `CTime::GetCurrentTime()`
- [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L445) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L449) **assignment_expression** `m_pItemCustom->wColor1 = wColor1`
- [L450](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L450) **assignment_expression** `m_pItemCustom->wColor2 = wColor2`
- [L452](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L452) **return_statement** `return TRUE;`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonItemid — [L455–469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L455-L469)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonItemid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L457](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L457) **init_declarator** `dlg( this )`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L458) **binary_expression** `dlg.DoModal() == IDOK`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L458) **call_expression** `dlg.DoModal()`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L458) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L459) **init_declarator** `sID = dlg.m_SELECTED`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L460) **call_expression** `GLItemMan::GetInstance()`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L460) **call_expression** `GLItemMan::GetInstance().GetItem( sID )`
- [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L460) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sID )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L461) **if_statement** `if ( !pItem )`
- [L461](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L461) **unary_expression** `!pItem`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L462) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sID.wMainID, sID.wSubID )`
- [L462](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L462) **call_expression** `GetSafeHwnd()`
- [L463](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L463) **return_statement** `return;`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L466) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, sID.wMainID )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L467) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, sID.wSubID )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisId — [L471–485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L471-L485)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisId()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L473](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L473) **init_declarator** `dlg( this )`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L474) **binary_expression** `dlg.DoModal() == IDOK`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L474) **call_expression** `dlg.DoModal()`
- [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L474) **if_statement** `if( dlg.DoModal() == IDOK )`
- [L475](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L475) **init_declarator** `sID = dlg.m_SELECTED`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L476) **call_expression** `GLItemMan::GetInstance()`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L476) **call_expression** `GLItemMan::GetInstance().GetItem( sID )`
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L476) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( sID )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L477) **if_statement** `if ( !pItem )`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L477) **unary_expression** `!pItem`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L478) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sID.wMainID, sID.wSubID )`
- [L478](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L478) **call_expression** `GetSafeHwnd()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L479) **return_statement** `return;`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L482) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, sID.wMainID )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L483) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, sID.wSubID )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDate — [L487–520](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L487-L520)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDate()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L489) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L489) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L490) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L490) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L492) **call_expression** `GLItemMan::GetInstance()`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L492) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L492) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L493) **if_statement** `if ( !pITEM )`
- [L493](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L493) **unary_expression** `!pITEM`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L494) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L494) **call_expression** `GetSafeHwnd()`
- [L495](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L495) **return_statement** `return;`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L498) **call_expression** `pITEM->sBasicOp.IsDISGUISE()`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L498) **if_statement** `if ( !pITEM->sBasicOp.IsDISGUISE() )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L498) **unary_expression** `!pITEM->sBasicOp.IsDISGUISE()`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L499) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L499) **call_expression** `GetSafeHwnd()`
- [L500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L500) **return_statement** `return;`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L503) **call_expression** `pITEM->IsTIMELMT()`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L503) **if_statement** `if ( !pITEM->IsTIMELMT() )`
- [L503](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L503) **unary_expression** `!pITEM->IsTIMELMT()`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L504) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L504) **call_expression** `GetSafeHwnd()`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L505) **return_statement** `return;`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L508) **call_expression** `CTime::GetCurrentTime()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L508) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L508) **init_declarator** `tTimeCur = CTime::GetCurrentTime().GetTime()`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L510) **binary_expression** `m_tDisguiseDate > tTimeCur`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L510) **if_statement** `if ( m_tDisguiseDate > tTimeCur )`
- [L511](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L511) **assignment_expression** `tTimeCur = m_tDisguiseDate`
- [L513](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L513) **init_declarator** `dlg( this )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L514) **call_expression** `CTime::GetCurrentTime()`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L514) **call_expression** `CTime::GetCurrentTime().GetTime()`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L514) **call_expression** `dlg.DateSetMin( CTime::GetCurrentTime().GetTime() )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L515) **call_expression** `dlg.DateTimeSet( tTimeCur )`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L516) **binary_expression** `dlg.DoModal() == IDOK`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L516) **call_expression** `dlg.DoModal()`
- [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L516) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L517) **assignment_expression** `m_tDisguiseDate = dlg.DateTimeGet()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L517) **call_expression** `dlg.DateTimeGet()`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L518) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_DATE, _HLIB::cstring_timet12( m_tDisguiseDate ).GetString() )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L518) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate )`
- [L518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L518) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate ).GetString()`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisRemove — [L522–526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L522-L526)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L524) **call_expression** `NATIVEID_NULL()`
- [L524](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L524) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, NATIVEID_NULL().wMainID )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L525) **call_expression** `NATIVEID_NULL()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L525) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, NATIVEID_NULL().wSubID )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDefault — [L528–561](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L528-L561)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonDisDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L530) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L530) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L530) **call_expression** `GetSafeHwnd()`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L530) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L531) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L531) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L532) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L532](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L532) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L534) **call_expression** `GLItemMan::GetInstance()`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L534) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L534) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L535) **if_statement** `if ( !pITEM )`
- [L535](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L535) **unary_expression** `!pITEM`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L536) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L536) **call_expression** `GetSafeHwnd()`
- [L537](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L537) **return_statement** `return;`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L540) **call_expression** `pITEM->sBasicOp.IsDISGUISE()`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L540) **if_statement** `if ( !pITEM->sBasicOp.IsDISGUISE() )`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L540) **unary_expression** `!pITEM->sBasicOp.IsDISGUISE()`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L541) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L541) **call_expression** `GetSafeHwnd()`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L542) **return_statement** `return;`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L545) **call_expression** `pITEM->IsTIMELMT()`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L545) **if_statement** `if ( !pITEM->IsTIMELMT() )`
- [L545](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L545) **unary_expression** `!pITEM->IsTIMELMT()`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L546) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L546](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L546) **call_expression** `GetSafeHwnd()`
- [L547](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L547) **return_statement** `return;`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L550) **binary_expression** `pITEM->sDrugOp.tTIME_LMT != 0`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L550) **if_statement** `if ( pITEM->sDrugOp.tTIME_LMT != 0 )`
- [L551](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L551) **init_declarator** `&tTIME = m_tDisguiseDate`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L552) **call_expression** `CTime::GetCurrentTime()`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L552) **init_declarator** `tCurTime = CTime::GetCurrentTime()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L554) **init_declarator** `tLMT (pITEM->sDrugOp.tTIME_LMT)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L555) **assignment_expression** `tLMT += CTimeSpan(0,0,05,0)`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L555) **call_expression** `CTimeSpan(0,0,05,0)`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L556) **assignment_expression** `tSeedTime = tCurTime + tLMT`
- [L556](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L556) **binary_expression** `tCurTime + tLMT`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L557) **assignment_expression** `tTIME = tSeedTime.GetTime()`
- [L557](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L557) **call_expression** `tSeedTime.GetTime()`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L558) **call_expression** `SetWin_Text( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_DATE, _HLIB::cstring_timet12( m_tDisguiseDate ).GetString() )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L558) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L558) **call_expression** `_HLIB::cstring_timet12( m_tDisguiseDate ).GetString()`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonPreset — [L563–594](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L563-L594)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonPreset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L565) **call_expression** `m_cPreset.GetCurSel()`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L565) **init_declarator** `nIndex = m_cPreset.GetCurSel()`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L566) **binary_expression** `nIndex == CB_ERR`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L566) **if_statement** `if ( nIndex == CB_ERR )`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L567) **return_statement** `return;`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L570) **call_expression** `m_cPreset.GetItemData( nIndex )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L570) **cast_expression** `(WORD)m_cPreset.GetItemData( nIndex )`
- [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L570) **init_declarator** `wID = (WORD)m_cPreset.GetItemData( nIndex )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L571) **call_expression** `CGMToolPresetItem::GetInstance()`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L571) **call_expression** `CGMToolPresetItem::GetInstance().PresetItemGet( wID )`
- [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L571) **init_declarator** `* pPRESET = CGMToolPresetItem::GetInstance().PresetItemGet( wID )`
- [L572](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L572) **if_statement** `if ( pPRESET )`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L573) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DAMAGE, pPRESET->cDAMAGE )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L574) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DEFENSE, pPRESET->cDEFENSE )`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L576) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_FIRE, pPRESET->cRESFIRE )`
- [L577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L577) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ICE, pPRESET->cRESICE )`
- [L578](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L578) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_ELECTRIC, pPRESET->cRESELECT )`
- [L579](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L579) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_POISON, pPRESET->cRESPOISON )`
- [L580](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L580) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RES_SPIRIT, pPRESET->cRESSPIRIT )`
- [L582](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L582) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_1, pPRESET->cOPTIONTYPE1 )`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L583) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_2, pPRESET->cOPTIONTYPE2 )`
- [L584](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L584) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_3, pPRESET->cOPTIONTYPE3 )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L585) **call_expression** `SetWin_Combo_Sel( this, IDC_SITEMCUSTOM_EDIT_COMBO_RV_4, pPRESET->cOPTIONTYPE4 )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L587) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_1, pPRESET->nOPTIONVAL1 )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L588) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_2, pPRESET->nOPTIONVAL2 )`
- [L589](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L589) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_3, pPRESET->nOPTIONVAL3 )`
- [L590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L590) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_RV_4, pPRESET->nOPTIONVAL4 )`
- [L592](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L592) **call_expression** `SetWin_Check( this, IDC_SITEMCUSTOM_EDIT_CHECK_NONDROP, pPRESET->bNONDROP )`


### CDlgSItemCustomEdit::OnBnClickedOk — [L596–601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L596-L601)

`void CDlgSItemCustomEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L598) **call_expression** `DataSave()`
- [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L598) **if_statement** `if ( DataSave() )`
- [L599](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L599) **call_expression** `CDialog::OnOK()`


### CDlgSItemCustomEdit::OnBnClickedCancel — [L603–606](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L603-L606)

`void CDlgSItemCustomEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L605](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L605) **call_expression** `CDialog::OnCancel()`


### CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemMid — [L608–614](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L608-L614)

`void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L610–613](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L610-L613) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_NAME )`


### CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemSid — [L616–622](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L616-L622)

`void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditItemSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L618–621](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L618-L621) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_NAME )`


### CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisMid — [L624–630](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L624-L630)

`void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L626–629](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L626-L629) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_NAME )`


### CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisSid — [L632–638](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L632-L638)

`void CDlgSItemCustomEdit::OnEnChangeSitemcustomEditEditDisSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L634–637](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L634-L637) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_NAME )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor1 — [L640–655](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L640-L655)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor1()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L643) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1 )`
- [L643](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L643) **init_declarator** `wColor = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1 )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L644) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L644](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L644) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L650) **binary_expression** `dlg.DoModal () == IDOK`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L650) **call_expression** `dlg.DoModal ()`
- [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L650) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L652) **call_expression** `dlg.GetColor()`
- [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L652) **init_declarator** `crNewColor = dlg.GetColor()`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L653) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L653) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L653](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L653) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor2 — [L657–672](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L657-L672)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColor2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L660) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2 )`
- [L660](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L660) **init_declarator** `wColor = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2 )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L661) **call_expression** `_HLIB::color_dword_word( wColor )`
- [L661](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L661) **init_declarator** `dwColor = _HLIB::color_dword_word( wColor )`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L667) **binary_expression** `dlg.DoModal () == IDOK`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L667) **call_expression** `dlg.DoModal ()`
- [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L667) **if_statement** `if (dlg.DoModal () == IDOK)`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L669) **call_expression** `dlg.GetColor()`
- [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L669) **init_declarator** `crNewColor = dlg.GetColor()`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L670) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, _HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) ) )`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L670) **call_expression** `_HLIB::color_argb_rgb(crNewColor)`
- [L670](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L670) **call_expression** `_HLIB::color_word_dword( _HLIB::color_argb_rgb(crNewColor) )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefault — [L674–686](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L674-L686)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L677) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID )`
- [L677](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L677) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L678) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID )`
- [L678](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L678) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L680) **call_expression** `GLItemMan::GetInstance()`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L680) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L680) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L681) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L681](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L681) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L683](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L683) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, pitem_data_check->sBasicOp.wItemColor1 )`
- [L684](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L684) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, pitem_data_check->sBasicOp.wItemColor2 )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultCostume — [L688–700](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L688-L700)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultCostume()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L691) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L691](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L691) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L692) **call_expression** `GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L692](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L692) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L694) **call_expression** `GLItemMan::GetInstance()`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L694) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L694) **init_declarator** `* pitem_data_check = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L695) **binary_expression** `pitem_data_check && pitem_data_check->sBasicOp.bItemColor`
- [L695](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L695) **if_statement** `if ( pitem_data_check && pitem_data_check->sBasicOp.bItemColor )`
- [L697](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L697) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, pitem_data_check->sBasicOp.wItemColor1 )`
- [L698](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L698) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, pitem_data_check->sBasicOp.wItemColor2 )`


### CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultReset — [L702–707](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L702-L707)

`void CDlgSItemCustomEdit::OnBnClickedSitemcustomEditButtonColorDefaultReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L705](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L705) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_1, ITEMCOLOR_WHITE )`
- [L706](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L706) **call_expression** `SetWin_Num_int( this, IDC_SITEMCUSTOM_EDIT_EDIT_COLOR_2, ITEMCOLOR_WHITE )`


## Global, member initializer and inline expression evidence
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L27) **call_expression** `IMPLEMENT_DYNAMIC(CDlgSItemCustomEdit, CDialog)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L70) **call_expression** `BEGIN_MESSAGE_MAP(CDlgSItemCustomEdit, CDialog)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_ITEMID, OnBnClickedSitemcustomEditButtonItemid)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_DIS_ID, OnBnClickedSitemcustomEditButtonDisId)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_DIS_DATE, OnBnClickedSitemcustomEditButtonDisDate)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_DIS_REMOVE, OnBnClickedSitemcustomEditButtonDisRemove)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_DIS_DEFAULT, OnBnClickedSitemcustomEditButtonDisDefault)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_PRESET, OnBnClickedSitemcustomEditButtonPreset)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L77) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L78) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L79) **call_expression** `ON_EN_CHANGE(IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_MID, OnEnChangeSitemcustomEditEditItemMid)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L80) **call_expression** `ON_EN_CHANGE(IDC_SITEMCUSTOM_EDIT_EDIT_ITEM_SID, OnEnChangeSitemcustomEditEditItemSid)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L81) **call_expression** `ON_EN_CHANGE(IDC_SITEMCUSTOM_EDIT_EDIT_DIS_MID, OnEnChangeSitemcustomEditEditDisMid)`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L82) **call_expression** `ON_EN_CHANGE(IDC_SITEMCUSTOM_EDIT_EDIT_DIS_SID, OnEnChangeSitemcustomEditEditDisSid)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L83) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_COLOR_1, OnBnClickedSitemcustomEditButtonColor1)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L84) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_COLOR_2, OnBnClickedSitemcustomEditButtonColor2)`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L85) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_COLOR_DEFAULT, OnBnClickedSitemcustomEditButtonColorDefault)`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L86) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_COLOR_DEFAULT_COSTUME, OnBnClickedSitemcustomEditButtonColorDefaultCostume)`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L87) **call_expression** `ON_BN_CLICKED(IDC_SITEMCUSTOM_EDIT_BUTTON_COLOR_DEFAULT_RESET, OnBnClickedSitemcustomEditButtonColorDefaultReset)`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L88) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L70)
- [`CTimeSpan`](../../symbols/66.md#sym-666a8e3810a59d705d9bcce0ca3f8115aacd28aa): [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L555)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L66)
- [`DataCheckItem`](../../symbols/0d.md#sym-0d1364c7ca58f3ff509936142490378db2b3db62): [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L610), [L618](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L618), [L626](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L626), [L634](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L634)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L139)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L598](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L598)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L140)
- [`DateSetMin`](../../symbols/7d.md#sym-7dc47661bffcdd3ab645040f5c4a0fa012f71569): [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L514)
- [`DateTimeGet`](../../symbols/37.md#sym-370c4c372a3a86efe1a9c16bc128b1a0b1585c93): [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L517)
- [`DateTimeSet`](../../symbols/6f.md#sym-6f9a107330df94fe1502db5e26048ec52f178d3d): [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L515)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L65)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L458), [L474](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L474), [L516](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L516), [L650](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L650), [L667](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L667)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L88)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L100), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L103), [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L106), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L109), [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L130)
- [`GetColor`](../../symbols/3e.md#sym-3e022faf1c7aeb9464839c68e983c7aa24318558): [L652](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L652), [L669](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L669)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L122)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L565)
- [`GetCurrentTime`](../../symbols/16.md#sym-16b39430f26563609bf8c1638441c269b636340d): [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L303), [L445](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L445), [L508](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L508), [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L514), [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L552)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L316), [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L322), [L328](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L328), [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L334), [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L340), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L346), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L352), [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L379), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L385), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L391), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L397), [L403](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L403)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L115), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L285), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L291), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L460), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L476), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L492), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L534), [L571](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L571), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L680), [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L694)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L285), [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L291), [L460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L460), [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L476), [L492](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L492), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L534), [L680](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L680), [L694](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L694)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L570](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgSItemCustomEdit.cpp#L570)
