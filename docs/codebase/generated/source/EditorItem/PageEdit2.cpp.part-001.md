# RanSource/EditorItem/PageEdit2.cpp — part 1

[Back to file index](PageEdit2.cpp.md)

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorItem/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L5) `EditorItem.h` — relative-exact: [RanSource/EditorItem/EditorItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/EditorItem.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L6) `PageEdit2.h` — relative-exact: [RanSource/EditorItem/PageEdit2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorItem/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L10) `GLStringTable.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLStringTable.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLStringTable.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L11) `GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L12) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L13) `GLItemDef.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemDef.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemDef.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L14) `ItemBox.h` — relative-exact: [RanSource/EditorItem/ItemBox.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/ItemBox.h)
- [L15](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L15) `ItemBoxR.h` — relative-exact: [RanSource/EditorItem/ItemBoxR.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/ItemBoxR.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L16) `GLCrowData.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCrowData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCrowData.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L17) `Crow.h` — relative-exact: [RanSource/EditorItem/Crow.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/Crow.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L18) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L19) `.\pageedit2.h` — relative-casefold: [RanSource/EditorItem/PageEdit2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.h)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L20) `DlgItem.h` — relative-exact: [RanSource/EditorItem/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/DlgItem.h)


## Function list
- [L28–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L28-L38) `CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL )` → [`CPageEdit2`](../../symbols/5c.md#sym-5c7b7cee194e430e4e87f80109580b11c012e595)
- [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L40-L44) `CPageEdit2::~CPageEdit2()` → [`~CPageEdit2`](../../symbols/a2.md#sym-a2a156a70f326cca3b430a7cb481a37e7850e926)
- [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L46-L53) `void CPageEdit2::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L85–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L85-L124) `BOOL CPageEdit2::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L126–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L126-L139) `BOOL CPageEdit2::ItemSet ( SITEM* pItem )` → [`ItemSet`](../../symbols/a8.md#sym-a80658406d6024db0bfdca6ee38af6f9c0907ee9)
- [L141–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L141-L144) `void CPageEdit2::ItemClear ()` → [`ItemClear`](../../symbols/cf.md#sym-cf89b057fa8a35d33134343230de829958a02678)
- [L147–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L147-L158) `void CPageEdit2::OnBnClickedButtonPageSave()` → [`OnBnClickedButtonPageSave`](../../symbols/33.md#sym-336f5952aa1acaed56d78a1ccc69914bfaec5d70)
- [L160–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L160-L165) `void CPageEdit2::OnBnClickedButtonPageCancel()` → [`OnBnClickedButtonPageCancel`](../../symbols/cc.md#sym-cce765c62709b09a5beaf2f0603d7a9f99505339)
- [L167–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L167-L177) `void CPageEdit2::OnBnClickedButtonPageBack()` → [`OnBnClickedButtonPageBack`](../../symbols/16.md#sym-16a2e40a7eed25c16fdb4aebf18f6a8738dec91d)
- [L179–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L179-L182) `void CPageEdit2::OnCbnSelchangeComboBlowType()` → [`OnCbnSelchangeComboBlowType`](../../symbols/bc.md#sym-bc6854bdb515e8912f8fbdbb14ab984c0439c0a8)
- [L184–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L184-L202) `void CPageEdit2::InitBlow()` → [`InitBlow`](../../symbols/0a.md#sym-0a69dd1e33ebcfe7951711731c24d7f28cfe8e67)
- [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L204-L207) `void CPageEdit2::OnCbnSelchangeComboQuestionType()` → [`OnCbnSelchangeComboQuestionType`](../../symbols/5d.md#sym-5d33cc980b5cc43f82112c5020792e87ed3fb2bb)
- [L209–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L209-L231) `void CPageEdit2::InitQuestion()` → [`InitQuestion`](../../symbols/3c.md#sym-3c1bc672ee2f1b3d39fa14fd9135038b00da42bd)
- [L233–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L233-L236) `void CPageEdit2::OnCbnSelchangeComboDrugType()` → [`OnCbnSelchangeComboDrugType`](../../symbols/f0.md#sym-f0a4d98f43c5276aa6729f61e77406e2ab8b77c0)
- [L238–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L238-L250) `void CPageEdit2::InitDrug()` → [`InitDrug`](../../symbols/e8.md#sym-e8877385d8688ca9d0ceb4277b1689ed0b6d07c7)
- [L252–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L252-L277) `void CPageEdit2::InitBox()` → [`InitBox`](../../symbols/cc.md#sym-cc9b52c956318150e7f3b5c3623d704c60ba1384)
- [L279–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L279-L292) `void CPageEdit2::OnBnClickedButtonBoxUp()` → [`OnBnClickedButtonBoxUp`](../../symbols/10.md#sym-1021c98ea1bc28a2b0d9fe99d1055521443d4fb7)
- [L294–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L294-L307) `void CPageEdit2::OnBnClickedButtonBoxDown()` → [`OnBnClickedButtonBoxDown`](../../symbols/46.md#sym-46a0df6e192deaad6925bf9c438c5e46feca98e3)
- [L309–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L309-L317) `void CPageEdit2::OnBnClickedButtonBoxDel()` → [`OnBnClickedButtonBoxDel`](../../symbols/63.md#sym-63040d422589a13774fed2c2dad714955823a201)
- [L319–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L319-L353) `void CPageEdit2::OnBnClickedButtonBoxInsert()` → [`OnBnClickedButtonBoxInsert`](../../symbols/e1.md#sym-e11c22f7d455ddc03701c5d43c909a3a4cc62578)
- [L355–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L355-L371) `void CPageEdit2::OnBnClickedButtonBoxAdd()` → [`OnBnClickedButtonBoxAdd`](../../symbols/4f.md#sym-4fdf8f0afaaa47edbf2908a282040784c1279c01)
- [L373–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L373-L400) `void CPageEdit2::InitBoxR()` → [`InitBoxR`](../../symbols/77.md#sym-77886b74b9bfa6310b876673dcc56c5a968b7ffd)
- [L402–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L402-L418) `void CPageEdit2::OnBnClickedButtonBoxAdd2()` → [`OnBnClickedButtonBoxAdd2`](../../symbols/73.md#sym-734ff82f2dbfae249c2a7071692a783fc7d0dcc1)
- [L420–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L420-L428) `void CPageEdit2::OnBnClickedButtonBoxDel2()` → [`OnBnClickedButtonBoxDel2`](../../symbols/0c.md#sym-0cb02a5384f559c749bbf46c44b2e6786eaf2790)
- [L430–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L430-L444) `void CPageEdit2::OnBnClickedButtonBoxUp2()` → [`OnBnClickedButtonBoxUp2`](../../symbols/6c.md#sym-6ce8b711a726442c0900ec88da9e9d2f53390d02)
- [L446–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L446-L460) `void CPageEdit2::OnBnClickedButtonBoxDown2()` → [`OnBnClickedButtonBoxDown2`](../../symbols/ee.md#sym-eeede3f22ec5bd19450ec9a5e11baa1e02f61550)
- [L462–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L462-L472) `void CPageEdit2::OnBnClickedButtonBoxInsert2()` → [`OnBnClickedButtonBoxInsert2`](../../symbols/14.md#sym-14bdfaea759424109d78297c7d22a8fa73816d68)
- [L474–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L474-L500) `void CPageEdit2::InitPetSkin()` → [`InitPetSkin`](../../symbols/3f.md#sym-3fdc4187e83de66c4a40da1046df81477f34323a)
- [L502–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L502-L518) `void CPageEdit2::OnBnClickedButtonPsInsert()` → [`OnBnClickedButtonPsInsert`](../../symbols/2a.md#sym-2a78bf9bf2e1d4ec0ce5a17b9f0d45049e64290c)
- [L520–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L520-L536) `void CPageEdit2::OnBnClickedButtonPsAdd()` → [`OnBnClickedButtonPsAdd`](../../symbols/29.md#sym-29c2c2f0837411bb1696e206f9453b017c21d8bb)
- [L538–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L538-L544) `void CPageEdit2::OnBnClickedButtonPsDel()` → [`OnBnClickedButtonPsDel`](../../symbols/11.md#sym-1198f185f3774027c39473b8ff3c83c026b4354a)
- [L547–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L547-L559) `void CPageEdit2::InitRVCard()` → [`InitRVCard`](../../symbols/bf.md#sym-bf9d7861cddd17d04c3e5ed92a08b7cde7b1c2cb)
- [L562–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L562-L568) `void CPageEdit2::OnBnClickedButtonRvcardSet()` → [`OnBnClickedButtonRvcardSet`](../../symbols/ca.md#sym-caef15aecc4d3295fc9b197bce27637520d45d47)
- [L571–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L571-L577) `void CPageEdit2::OnBnClickedButtonRvcardDel()` → [`OnBnClickedButtonRvcardDel`](../../symbols/7b.md#sym-7b24de64ef61029c77c2d9fc001a392fb8751d32)
- [L579–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L579-L590) `void CPageEdit2::OnBnClickedButtonWrapperBox()` → [`OnBnClickedButtonWrapperBox`](../../symbols/70.md#sym-7061d6c256728f7c4acfc9db1d2a72a87fbc2060)
- [L592–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L592-L596) `void CPageEdit2::OnEnChangeEditWrapperBoxMid()` → [`OnEnChangeEditWrapperBoxMid`](../../symbols/61.md#sym-616fd0dd7734c464b76ba2f7b8bf1a92263bbedd)
- [L598–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L598-L602) `void CPageEdit2::OnEnChangeEditWrapperBoxSid()` → [`OnEnChangeEditWrapperBoxSid`](../../symbols/fe.md#sym-fec41fa40881ff444deb62653ff0bc89bcf161f7)
- [L605–612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L605-L612) `void CPageEdit2::CheckWrapperBox()` → [`CheckWrapperBox`](../../symbols/25.md#sym-257bb6c4636e757eca37b7e833180ae5e8a37d5c)


### CPageEdit2::CPageEdit2 — [L28–38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L28-L38)

`CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L32) **assignment_expression** `m_bDlgInit = FALSE`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L33) **assignment_expression** `m_pFont = new CFont()`
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L33) **new_expression** `new CFont()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L34) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L36) **assignment_expression** `m_pItem = NULL`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L37) **assignment_expression** `m_pDummyItem = new SITEM`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L37) **new_expression** `new SITEM`


### CPageEdit2::~CPageEdit2 — [L40–44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L40-L44)

`CPageEdit2::~CPageEdit2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L42) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L43) **call_expression** `SAFE_DELETE ( m_pDummyItem )`


### CPageEdit2::DoDataExchange — [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L46-L53)

`void CPageEdit2::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L48) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L49) **call_expression** `DDX_Control(pDX, IDC_LIST_BOX, m_listBOX)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L50) **call_expression** `DDX_Control(pDX, IDC_LIST_BOX2, m_listBOXR)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L51) **call_expression** `DDX_Control(pDX, IDC_LIST_PETSKIN, m_listPetSkin )`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L52) **call_expression** `DDX_Control(pDX, IDC_LIST_RVCARD, m_listRVCardSet )`


### CPageEdit2::OnInitDialog — [L85–124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L85-L124)

`BOOL CPageEdit2::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L87) **call_expression** `CPropertyPage::OnInitDialog()`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L88) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L89) **assignment_expression** `m_bDlgInit = TRUE`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95) **binary_expression** `m_listPetSkin.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95) **binary_expression** `m_listPetSkin.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95) **call_expression** `m_listPetSkin.GetExtendedStyle()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95) **call_expression** `m_listPetSkin.SetExtendedStyle ( m_listPetSkin.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L96) **call_expression** `m_listPetSkin.GetClientRect ( &rectCtrl )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L97) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L97) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L99) **init_declarator** `nColumnCount = 4`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L100) **init_declarator** `* szColumnName1[nColumnCount] = { "<string>", "<string>", "<string>", "<string>" }`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L101) **init_declarator** `nColumnWidthPercent1[nColumnCount] = { 15, 50, 17, 18 }`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L103) **binary_expression** `i < nColumnCount`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L103) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L103) **init_declarator** `i = 0`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L103) **update_expression** `i++`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L105) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L105) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L106) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L107) **assignment_expression** `lvColumn.pszText = szColumnName1[i]`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L108) **assignment_expression** `lvColumn.iSubItem = i`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L109) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L109) **binary_expression** `( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L109) **binary_expression** `lnWidth*nColumnWidthPercent1[i]`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L110) **call_expression** `m_listPetSkin.InsertColumn (i, &lvColumn )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114) **binary_expression** `m_listRVCardSet.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114) **binary_expression** `m_listRVCardSet.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114) **call_expression** `m_listRVCardSet.GetExtendedStyle()`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114) **call_expression** `m_listRVCardSet.SetExtendedStyle ( m_listRVCardSet.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L115) **call_expression** `m_listRVCardSet.GetClientRect ( &rectCtrl )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L116) **binary_expression** `( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L116) **binary_expression** `70* ( rectCtrl.right - rectCtrl.left )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L116) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L116) **call_expression** `m_listRVCardSet.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 70* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L117) **binary_expression** `( 30* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L117) **binary_expression** `30* ( rectCtrl.right - rectCtrl.left )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L117) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L117) **call_expression** `m_listRVCardSet.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 30* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L120) **call_expression** `DataDefault()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L121) **call_expression** `DataShow()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L123) **return_statement** `return TRUE;`


### CPageEdit2::ItemSet — [L126–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L126-L139)

`BOOL CPageEdit2::ItemSet ( SITEM* pItem )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L128) **if_statement** `if ( m_pItem )`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L128) **return_statement** `return FALSE;`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L129) **assignment_expression** `m_pItem = pItem`
- [L130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L130) **assignment_expression** `*m_pDummyItem = *m_pItem`
- [L132](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L132) **if_statement** `if ( m_bDlgInit )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L134) **call_expression** `DataDefault()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L135) **call_expression** `DataShow()`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L138) **return_statement** `return TRUE;`


### CPageEdit2::ItemClear — [L141–144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L141-L144)

`void CPageEdit2::ItemClear ()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L143) **assignment_expression** `m_pItem = NULL`


### CPageEdit2::OnBnClickedButtonPageSave — [L147–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L147-L158)

`void CPageEdit2::OnBnClickedButtonPageSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L149) **call_expression** `DataSave()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L149) **if_statement** `if ( !DataSave() )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L149) **return_statement** `return;`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L149) **unary_expression** `!DataSave()`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L152) **assignment_expression** `sItemNode.m_sItem = *m_pDummyItem`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L154) **call_expression** `GLItemMan::GetInstance()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L154) **call_expression** `GLItemMan::GetInstance().InsertItem ( m_pDummyItem->sBasicOp.sNativeID, &sItemNode )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L156) **assignment_expression** `m_pItem = NULL`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L157) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`


### CPageEdit2::OnBnClickedButtonPageCancel — [L160–165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L160-L165)

`void CPageEdit2::OnBnClickedButtonPageCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L162) **assignment_expression** `m_pItem = NULL`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L163) **if_statement** `if ( m_pSheetTab )`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L164) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`


### CPageEdit2::OnBnClickedButtonPageBack — [L167–177](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L167-L177)

`void CPageEdit2::OnBnClickedButtonPageBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L169) **call_expression** `DataSave()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L169) **if_statement** `if ( !DataSave() )`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L169) **return_statement** `return;`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L169) **unary_expression** `!DataSave()`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L172) **assignment_expression** `sItemNode.m_sItem = *m_pDummyItem`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L173) **call_expression** `GLItemMan::GetInstance()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L173) **call_expression** `GLItemMan::GetInstance().InsertItem ( m_pDummyItem->sBasicOp.sNativeID, &sItemNode )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L175) **call_expression** `m_pSheetTab->ActivePageEdit1( m_CallPage, m_pItem )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L176) **assignment_expression** `m_pItem = NULL`


### CPageEdit2::OnCbnSelchangeComboBlowType — [L179–182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L179-L182)

`void CPageEdit2::OnCbnSelchangeComboBlowType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L181) **call_expression** `InitBlow()`


### CPageEdit2::InitBlow — [L184–202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L184-L202)

`void CPageEdit2::InitBlow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L186) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L186) **call_expression** `static_cast<EMSTATE_BLOW> ( GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE ))`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L186) **init_declarator** `emTYPE = static_cast<EMSTATE_BLOW> ( GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE ))`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L188) **binary_expression** `emTYPE!=EMBLOW_NONE`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L188) **init_declarator** `bSTATE_BLOW = ( emTYPE!=EMBLOW_NONE )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L189) **init_declarator** `bBLOW_VAR1(TRUE)`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L189) **init_declarator** `bBLOW_VAR2(TRUE)`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L190) **call_expression** `COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L190) **init_declarator** `*szBLOW_VAR1 = COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L191) **call_expression** `COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L191) **init_declarator** `*szBLOW_VAR2 = COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192) **assignment_expression** `bBLOW_VAR1 = FALSE`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192) **call_expression** `COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192) **call_expression** `strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192) **if_statement** `if ( !strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()) )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192) **unary_expression** `!strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193) **assignment_expression** `bBLOW_VAR2 = FALSE`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193) **call_expression** `COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193) **call_expression** `strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193) **if_statement** `if ( !strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()) )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193) **unary_expression** `!strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L195) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_TIME, bSTATE_BLOW )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L196) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_CHANCE, bSTATE_BLOW )`
- [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L197) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR1, bBLOW_VAR1 )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L198) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR2, bBLOW_VAR2 )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L200) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_OPTION1, szBLOW_VAR1 )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L201) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_OPTION2, szBLOW_VAR2 )`


### CPageEdit2::OnCbnSelchangeComboQuestionType — [L204–207](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L204-L207)

`void CPageEdit2::OnCbnSelchangeComboQuestionType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L206) **call_expression** `InitQuestion()`


### CPageEdit2::InitQuestion — [L209–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L209-L231)

`void CPageEdit2::InitQuestion()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L211) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_QUESTION_TYPE )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L211) **call_expression** `static_cast<EMITEM_QUESTION> ( GetWin_Combo_Sel( this, IDC_COMBO_QUESTION_TYPE ))`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L211) **init_declarator** `emTYPE = static_cast<EMITEM_QUESTION> ( GetWin_Combo_Sel( this, IDC_COMBO_QUESTION_TYPE ))`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L213) **binary_expression** `emTYPE!=QUESTION_NONE`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L213) **init_declarator** `bQUESTION = ( emTYPE!=QUESTION_NONE )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L214) **binary_expression** `emTYPE==QUESTION_EXP_GET`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L214) **init_declarator** `bEXP = ( emTYPE==QUESTION_EXP_GET )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **binary_expression** `emTYPE==QUESTION_BOMB`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **binary_expression** `emTYPE==QUESTION_EXP_GET`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **binary_expression** `emTYPE==QUESTION_EXP_GET \|\| emTYPE==QUESTION_BOMB`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **binary_expression** `emTYPE==QUESTION_EXP_GET \|\| emTYPE==QUESTION_BOMB \|\| emTYPE==QUESTION_MOBGEN`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **binary_expression** `emTYPE==QUESTION_MOBGEN`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L215) **init_declarator** `bNOTIME = ( emTYPE==QUESTION_EXP_GET \|\| emTYPE==QUESTION_BOMB \|\| emTYPE==QUESTION_MOBGEN )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L216) **init_declarator** `bQUESTION_VAR1(TRUE)`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L216) **init_declarator** `bQUESTION_VAR2(TRUE)`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L218) **call_expression** `COMMENT::ITEM_QUE_VAR1[emTYPE].c_str()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L218) **init_declarator** `*sVAR1 = COMMENT::ITEM_QUE_VAR1[emTYPE].c_str()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L219) **call_expression** `COMMENT::ITEM_QUE_VAR2[emTYPE].c_str()`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L219) **init_declarator** `*sVAR2 = COMMENT::ITEM_QUE_VAR2[emTYPE].c_str()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220) **assignment_expression** `bQUESTION_VAR1 = FALSE`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220) **call_expression** `COMMENT::ITEM_QUE_VAR1[QUESTION_NONE].c_str()`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220) **call_expression** `strcmp(sVAR1, COMMENT::ITEM_QUE_VAR1[QUESTION_NONE].c_str())`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220) **if_statement** `if ( !strcmp(sVAR1, COMMENT::ITEM_QUE_VAR1[QUESTION_NONE].c_str()) )`
- [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220) **unary_expression** `!strcmp(sVAR1, COMMENT::ITEM_QUE_VAR1[QUESTION_NONE].c_str())`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221) **assignment_expression** `bQUESTION_VAR2 = FALSE`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221) **call_expression** `COMMENT::ITEM_QUE_VAR2[QUESTION_NONE].c_str()`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221) **call_expression** `strcmp(sVAR2, COMMENT::ITEM_QUE_VAR2[QUESTION_NONE].c_str())`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221) **if_statement** `if ( !strcmp(sVAR2, COMMENT::ITEM_QUE_VAR2[QUESTION_NONE].c_str()) )`
- [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221) **unary_expression** `!strcmp(sVAR2, COMMENT::ITEM_QUE_VAR2[QUESTION_NONE].c_str())`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L223) **binary_expression** `bQUESTION && !bNOTIME`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L223) **call_expression** `SetWin_Enable ( this, IDC_EDIT_QUESTION_TIME, bQUESTION && !bNOTIME )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L223) **unary_expression** `!bNOTIME`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L224) **call_expression** `SetWin_Enable ( this, IDC_EDIT_QUESTION_VAR1, bEXP )`
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L225) **call_expression** `SetWin_Enable ( this, IDC_EDIT_QUESTION_VAR2, bQUESTION_VAR1 )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L226) **call_expression** `SetWin_Enable ( this, IDC_EDIT_QUESTION_VAR3, bQUESTION_VAR2 )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L228) **call_expression** `SetWin_Text ( this, IDC_STATIC_QUESTION_OPTION1, bEXP? "<string>":"<string>" )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L228) **conditional_expression** `bEXP? "<string>":"<string>"`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L229) **call_expression** `SetWin_Text ( this, IDC_STATIC_QUESTION_OPTION2, sVAR1 )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L230) **call_expression** `SetWin_Text ( this, IDC_STATIC_QUESTION_OPTION3, sVAR2 )`


### CPageEdit2::OnCbnSelchangeComboDrugType — [L233–236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L233-L236)

`void CPageEdit2::OnCbnSelchangeComboDrugType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L235) **call_expression** `InitDrug()`


### CPageEdit2::InitDrug — [L238–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L238-L250)

`void CPageEdit2::InitDrug()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L240) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_DRUG_TYPE )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L240) **call_expression** `static_cast<EMITEM_DRUG> ( GetWin_Combo_Sel( this, IDC_COMBO_DRUG_TYPE ))`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L240) **init_declarator** `emTYPE = static_cast<EMITEM_DRUG> ( GetWin_Combo_Sel( this, IDC_COMBO_DRUG_TYPE ))`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **binary_expression** `emTYPE == ITEM_DRUG_CURE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **binary_expression** `emTYPE == ITEM_DRUG_CURE \|\| emTYPE == ITEM_DRUG_HP_CURE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **binary_expression** `emTYPE == ITEM_DRUG_CURE \|\| emTYPE == ITEM_DRUG_HP_CURE \|\| emTYPE == ITEM_DRUG_HP_MP_SP_CURE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **binary_expression** `emTYPE == ITEM_DRUG_HP_CURE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **binary_expression** `emTYPE == ITEM_DRUG_HP_MP_SP_CURE`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L241) **init_declarator** `bCUREFLAG = ( emTYPE == ITEM_DRUG_CURE \|\| emTYPE == ITEM_DRUG_HP_CURE \|\| emTYPE == ITEM_DRUG_HP_MP_SP_CURE )`
- [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L242) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_NUMB, bCUREFLAG )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L243) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_STUN, bCUREFLAG )`
- [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L244) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_STONE, bCUREFLAG )`
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L245) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_BURN, bCUREFLAG )`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L246) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_FROZEN, bCUREFLAG )`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L247) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_MAD, bCUREFLAG )`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L248) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_POISON, bCUREFLAG )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L249) **call_expression** `SetWin_Enable( this, IDC_CHECK_CURE_CURSE, bCUREFLAG )`


### CPageEdit2::InitBox — [L252–277](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L252-L277)

`void CPageEdit2::InitBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L254) **call_expression** `m_listBOX.ResetContent()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L255) **call_expression** `m_listBOX.SetRedraw( FALSE )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L257) **binary_expression** `i<ITEM::SBOX::ITEM_SIZE`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L257) **for_statement** `for ( int i=0; i<ITEM::SBOX::ITEM_SIZE; ++i )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L257) **init_declarator** `i=0`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L257) **update_expression** `++i`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L259) **init_declarator** `sITEM = m_pDummyItem->sBox.sITEMS[i].nidITEM`
- [L260](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L260) **init_declarator** `dwAMOUNT = m_pDummyItem->sBox.sITEMS[i].dwAMOUNT`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L261) **binary_expression** `sITEM==SNATIVEID(false)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L261) **call_expression** `SNATIVEID(false)`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L261) **continue_statement** `continue;`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L261) **if_statement** `if ( sITEM==SNATIVEID(false) )`
- [L263](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L263) **init_declarator** `strNAME = "<string>"`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L264) **call_expression** `GLItemMan::GetInstance()`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L264) **call_expression** `GLItemMan::GetInstance().GetItem ( sITEM )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L264) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sITEM )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L265) **call_expression** `pItem->GetName()`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L265) **call_expression** `strNAME.Format ( "<string>", sITEM.wMainID, sITEM.wSubID, dwAMOUNT, pItem->GetName() )`
- [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L265) **if_statement** `if ( pItem )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L267) **call_expression** `m_listBOX.AddString ( strNAME )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L267) **init_declarator** `nIndex = m_listBOX.AddString ( strNAME )`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L268) **call_expression** `m_listBOX.SetItemData ( nIndex, i )`
- [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L271) **call_expression** `m_listBOX.SetRedraw( TRUE )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L273) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX_MID, 65535 )`
- [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L274) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX_SID, 65535 )`
- [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L275) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX_SID2, 65535 )`
- [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L276) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX_NUM, 1 )`


### CPageEdit2::OnBnClickedButtonBoxUp — [L279–292](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L279-L292)

`void CPageEdit2::OnBnClickedButtonBoxUp()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L281) **call_expression** `m_listBOX.GetCurSel()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L281) **init_declarator** `nSel = m_listBOX.GetCurSel()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L282) **call_expression** `m_listBOX.GetCount()`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L282) **init_declarator** `nCnt = m_listBOX.GetCount()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L283) **binary_expression** `nSel <=0`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L283) **binary_expression** `nSel <=0 \|\| nSel >= nCnt`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L283) **binary_expression** `nSel >= nCnt`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L283) **if_statement** `if ( nSel <=0 \|\| nSel >= nCnt )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L283) **return_statement** `return;`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L286) **assignment_expression** `sSelItem = m_pDummyItem->sBox.sITEMS[nSel]`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L287) **assignment_expression** `m_pDummyItem->sBox.sITEMS[nSel] = m_pDummyItem->sBox.sITEMS[nSel-1]`
- [L287](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L287) **binary_expression** `nSel-1`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L288) **assignment_expression** `m_pDummyItem->sBox.sITEMS[nSel-1] = sSelItem`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L288) **binary_expression** `nSel-1`
- [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L290) **call_expression** `InitBox()`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L291) **binary_expression** `nSel-1`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L291) **call_expression** `m_listBOX.SetCurSel( nSel-1)`


### CPageEdit2::OnBnClickedButtonBoxDown — [L294–307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L294-L307)

`void CPageEdit2::OnBnClickedButtonBoxDown()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L296) **call_expression** `m_listBOX.GetCurSel()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L296) **init_declarator** `nSel = m_listBOX.GetCurSel()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L297) **call_expression** `m_listBOX.GetCount()`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L297) **init_declarator** `nCnt = m_listBOX.GetCount()`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **binary_expression** `nCnt-1`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **binary_expression** `nSel <0`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **binary_expression** `nSel <0 \|\| nSel >= nCnt-1`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **binary_expression** `nSel >= nCnt-1`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **if_statement** `if ( nSel <0 \|\| nSel >= nCnt-1 )`
- [L298](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L298) **return_statement** `return;`
- [L301](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L301) **assignment_expression** `sSelItem = m_pDummyItem->sBox.sITEMS[nSel]`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L302) **assignment_expression** `m_pDummyItem->sBox.sITEMS[nSel] = m_pDummyItem->sBox.sITEMS[nSel+1]`
- [L302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L302) **binary_expression** `nSel+1`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L303) **assignment_expression** `m_pDummyItem->sBox.sITEMS[nSel+1] = sSelItem`
- [L303](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L303) **binary_expression** `nSel+1`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L305) **call_expression** `InitBox()`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L306) **binary_expression** `nSel+1`
- [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L306) **call_expression** `m_listBOX.SetCurSel( nSel+1)`


### CPageEdit2::OnBnClickedButtonBoxDel — [L309–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L309-L317)

`void CPageEdit2::OnBnClickedButtonBoxDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L311) **call_expression** `m_listBOX.GetCurSel()`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L311) **init_declarator** `nIndex = m_listBOX.GetCurSel()`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L312) **binary_expression** `nIndex==LB_ERR`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L312) **if_statement** `if ( nIndex==LB_ERR )`
- [L312](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L312) **return_statement** `return;`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L313) **call_expression** `m_listBOX.GetItemData ( nIndex )`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L313) **init_declarator** `dwID = m_listBOX.GetItemData ( nIndex )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L314) **call_expression** `m_pDummyItem->sBox.DEL ( (int)dwID )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L314) **cast_expression** `(int)dwID`
- [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L315) **call_expression** `m_listBOX.DeleteString ( nIndex )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L316) **call_expression** `InitBox ()`


### CPageEdit2::OnBnClickedButtonBoxInsert — [L319–353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L319-L353)

`void CPageEdit2::OnBnClickedButtonBoxInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L322) **assignment_expression** `sid.wMainID = GetWin_Num_int( this, IDC_EDIT_BOX_MID )`
- [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L322) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX_MID )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L323) **assignment_expression** `sid.wSubID = GetWin_Num_int( this, IDC_EDIT_BOX_SID )`
- [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L323) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX_SID )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L324) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX_SID2 )`
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L324) **init_declarator** `wEND = GetWin_Num_int( this, IDC_EDIT_BOX_SID2 )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L325) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX_NUM )`
- [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L325) **init_declarator** `nNUM = GetWin_Num_int( this, IDC_EDIT_BOX_NUM )`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L327) **binary_expression** `wEND != 65535`
- [L327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L327) **if_statement** `if ( wEND != 65535 )`
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L329) **init_declarator** `bInserted = FALSE`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L330) **binary_expression** `wEND+1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L330) **binary_expression** `wSTART < wEND+1`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L330) **for_statement** `for ( WORD wSTART = sid.wSubID; wSTART < wEND+1; ++ wSTART )`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L330) **init_declarator** `wSTART = sid.wSubID`
- [L330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L330) **update_expression** `++ wSTART`
- [L333](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L333) **assignment_expression** `sid2.wMainID = sid.wMainID`
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L334) **assignment_expression** `sid2.wSubID = wSTART`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L335) **call_expression** `GLItemMan::GetInstance()`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L335) **call_expression** `GLItemMan::GetInstance().GetItem( sid2 )`
- [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L335) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sid2 )`
- [L336](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L336) **if_statement** `if ( pITEM )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L337) **assignment_expression** `bInserted = m_pDummyItem->sBox.INSERT ( sid2, nNUM )`
- [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L337) **call_expression** `m_pDummyItem->sBox.INSERT ( sid2, nNUM )`
- [L340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L340) **if_statement** `if ( bInserted )`
- [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L341) **call_expression** `InitBox ()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L345) **call_expression** `GLItemMan::GetInstance()`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L345) **call_expression** `GLItemMan::GetInstance().GetItem( sid )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L345) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( sid )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L346) **if_statement** `if ( pITEM )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L348) **call_expression** `m_pDummyItem->sBox.INSERT ( sid, nNUM )`
- [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L348) **init_declarator** `bInserted = m_pDummyItem->sBox.INSERT ( sid, nNUM )`
- [L349](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L349) **if_statement** `if ( bInserted )`
- [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L350) **call_expression** `InitBox ()`


### CPageEdit2::OnBnClickedButtonBoxAdd — [L355–371](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L355-L371)

`void CPageEdit2::OnBnClickedButtonBoxAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L358) **binary_expression** `Dlg.DoModal() == IDOK`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L358) **call_expression** `Dlg.DoModal()`
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L358) **if_statement** `if ( Dlg.DoModal() == IDOK )`
- [L360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L360) **init_declarator** `bInserted = FALSE`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L361) **call_expression** `Dlg.m_vecSELECTED.begin()`
- [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L361) **init_declarator** `iter = Dlg.m_vecSELECTED.begin()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L362) **binary_expression** `iter != Dlg.m_vecSELECTED.end()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L362) **call_expression** `Dlg.m_vecSELECTED.end()`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L362) **for_statement** `for( ; iter != Dlg.m_vecSELECTED.end(); ++iter )`
- [L362](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L362) **update_expression** `++iter`
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L364) **init_declarator** `sITEMBOX = *iter`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L365) **assignment_expression** `bInserted = m_pDummyItem->sBox.INSERT ( sITEMBOX.nidITEM, sITEMBOX.dwAMOUNT )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L365) **call_expression** `m_pDummyItem->sBox.INSERT ( sITEMBOX.nidITEM, sITEMBOX.dwAMOUNT )`
- [L368](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L368) **if_statement** `if ( bInserted )`
- [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L369) **call_expression** `InitBox()`


### CPageEdit2::InitBoxR — [L373–400](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L373-L400)

`void CPageEdit2::InitBoxR()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L375) **call_expression** `m_listBOXR.ResetContent()`
- [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L376) **call_expression** `m_listBOXR.SetRedraw( FALSE )`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L378) **call_expression** `m_pDummyItem->sRandomBox.vecBOX.begin()`
- [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L378) **init_declarator** `iter = m_pDummyItem->sRandomBox.vecBOX.begin()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L379) **call_expression** `m_pDummyItem->sRandomBox.vecBOX.end()`
- [L379](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L379) **init_declarator** `iter_end = m_pDummyItem->sRandomBox.vecBOX.end()`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L381) **binary_expression** `iter!=iter_end`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L381) **for_statement** `for ( ; iter!=iter_end; ++iter )`
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L381) **update_expression** `++iter`
- [L383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L383) **init_declarator** `sITEM = iter->nidITEM`
- [L384](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L384) **init_declarator** `fRate = iter->fRATE`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L385) **binary_expression** `sITEM==SNATIVEID(false)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L385) **call_expression** `SNATIVEID(false)`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L385) **continue_statement** `continue;`
- [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L385) **if_statement** `if ( sITEM==SNATIVEID(false) )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L387) **init_declarator** `strNAME = "<string>"`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L388) **call_expression** `GLItemMan::GetInstance()`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L388) **call_expression** `GLItemMan::GetInstance().GetItem ( sITEM )`
- [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L388) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem ( sITEM )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L389) **call_expression** `pItem->GetName()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L389) **call_expression** `strNAME.Format ( "<string>", sITEM.wMainID, sITEM.wSubID, fRate, pItem->GetName() )`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L389) **if_statement** `if ( pItem )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L391) **call_expression** `m_listBOXR.AddString ( strNAME )`
- [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L391) **init_declarator** `nIndex = m_listBOXR.AddString ( strNAME )`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L392) **call_expression** `m_listBOXR.SetItemData ( nIndex, sITEM.dwID )`
- [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L395) **call_expression** `m_listBOXR.SetRedraw( TRUE )`
- [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L397) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX2_MID, 65535 )`
- [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L398) **call_expression** `SetWin_Num_int( this, IDC_EDIT_BOX2_SID, 65535 )`
- [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L399) **call_expression** `SetWin_Num_float( this, IDC_EDIT_BOX2_RATE, 1.0f )`


### CPageEdit2::OnBnClickedButtonBoxAdd2 — [L402–418](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L402-L418)

`void CPageEdit2::OnBnClickedButtonBoxAdd2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L405) **binary_expression** `Dlg.DoModal() == IDOK`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L405) **call_expression** `Dlg.DoModal()`
- [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L405) **if_statement** `if ( Dlg.DoModal() == IDOK )`
- [L407](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L407) **init_declarator** `bInserted = FALSE`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L408) **call_expression** `Dlg.m_vecSELECTED.begin()`
- [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L408) **init_declarator** `iter = Dlg.m_vecSELECTED.begin()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L409) **binary_expression** `iter != Dlg.m_vecSELECTED.end()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L409) **call_expression** `Dlg.m_vecSELECTED.end()`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L409) **for_statement** `for( ; iter != Dlg.m_vecSELECTED.end(); ++iter )`
- [L409](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L409) **update_expression** `++iter`
- [L411](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L411) **init_declarator** `sITEMBOX = *iter`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L412) **assignment_expression** `bInserted = m_pDummyItem->sRandomBox.INSERT ( sITEMBOX.nidITEM, sITEMBOX.fRATE )`
- [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L412) **call_expression** `m_pDummyItem->sRandomBox.INSERT ( sITEMBOX.nidITEM, sITEMBOX.fRATE )`
- [L415](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L415) **if_statement** `if ( bInserted )`
- [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L416) **call_expression** `InitBoxR()`


### CPageEdit2::OnBnClickedButtonBoxDel2 — [L420–428](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L420-L428)

`void CPageEdit2::OnBnClickedButtonBoxDel2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L422) **call_expression** `m_listBOXR.GetCurSel()`
- [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L422) **init_declarator** `nIndex = m_listBOXR.GetCurSel()`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L423) **binary_expression** `nIndex==LB_ERR`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L423) **if_statement** `if ( nIndex==LB_ERR )`
- [L423](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L423) **return_statement** `return;`
- [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L425) **call_expression** `m_pDummyItem->sRandomBox.DEL ( nIndex )`
- [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L426) **call_expression** `m_listBOXR.DeleteString ( nIndex )`
- [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L427) **call_expression** `InitBoxR()`


### CPageEdit2::OnBnClickedButtonBoxUp2 — [L430–444](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L430-L444)

`void CPageEdit2::OnBnClickedButtonBoxUp2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L432) **call_expression** `m_listBOXR.GetCurSel()`
- [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L432) **init_declarator** `nSel = m_listBOXR.GetCurSel()`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L433) **call_expression** `m_listBOXR.GetCount()`
- [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L433) **init_declarator** `nCnt = m_listBOXR.GetCount()`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L435) **binary_expression** `nSel <=0`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L435) **binary_expression** `nSel <=0 \|\| nSel >= nCnt`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L435) **binary_expression** `nSel >= nCnt`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L435) **if_statement** `if ( nSel <=0 \|\| nSel >= nCnt )`
- [L435](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L435) **return_statement** `return;`
- [L438](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L438) **assignment_expression** `sSelItem = m_pDummyItem->sRandomBox.vecBOX[nSel]`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L439) **assignment_expression** `m_pDummyItem->sRandomBox.vecBOX[nSel] = m_pDummyItem->sRandomBox.vecBOX[nSel-1]`
- [L439](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L439) **binary_expression** `nSel-1`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L440) **assignment_expression** `m_pDummyItem->sRandomBox.vecBOX[nSel-1] = sSelItem`
- [L440](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L440) **binary_expression** `nSel-1`
- [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L442) **call_expression** `InitBoxR()`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L443) **binary_expression** `nSel-1`
- [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L443) **call_expression** `m_listBOXR.SetCurSel( nSel-1 )`


### CPageEdit2::OnBnClickedButtonBoxDown2 — [L446–460](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L446-L460)

`void CPageEdit2::OnBnClickedButtonBoxDown2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L448) **call_expression** `m_listBOXR.GetCurSel()`
- [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L448) **init_declarator** `nSel = m_listBOXR.GetCurSel()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L449) **call_expression** `m_listBOXR.GetCount()`
- [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L449) **init_declarator** `nCnt = m_listBOXR.GetCount()`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **binary_expression** `nCnt-1`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **binary_expression** `nSel <0`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **binary_expression** `nSel <0 \|\| nSel >= nCnt-1`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **binary_expression** `nSel >= nCnt-1`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **if_statement** `if ( nSel <0 \|\| nSel >= nCnt-1 )`
- [L451](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L451) **return_statement** `return;`
- [L454](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L454) **assignment_expression** `sSelItem = m_pDummyItem->sRandomBox.vecBOX[nSel]`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L455) **assignment_expression** `m_pDummyItem->sRandomBox.vecBOX[nSel] = m_pDummyItem->sRandomBox.vecBOX[nSel+1]`
- [L455](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L455) **binary_expression** `nSel+1`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L456) **assignment_expression** `m_pDummyItem->sRandomBox.vecBOX[nSel+1] = sSelItem`
- [L456](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L456) **binary_expression** `nSel+1`
- [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L458) **call_expression** `InitBoxR()`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L459) **binary_expression** `nSel+1`
- [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L459) **call_expression** `m_listBOXR.SetCurSel( nSel+1 )`


### CPageEdit2::OnBnClickedButtonBoxInsert2 — [L462–472](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L462-L472)

`void CPageEdit2::OnBnClickedButtonBoxInsert2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L465) **assignment_expression** `sid.wMainID = GetWin_Num_int( this, IDC_EDIT_BOX2_MID )`
- [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L465) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX2_MID )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L466) **assignment_expression** `sid.wSubID = GetWin_Num_int( this, IDC_EDIT_BOX2_SID )`
- [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L466) **call_expression** `GetWin_Num_int( this, IDC_EDIT_BOX2_SID )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L467) **call_expression** `GetWin_Num_float( this, IDC_EDIT_BOX2_RATE )`
- [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L467) **init_declarator** `fPercent = GetWin_Num_float( this, IDC_EDIT_BOX2_RATE )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L469) **call_expression** `m_pDummyItem->sRandomBox.INSERT ( sid, fPercent )`
- [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L469) **init_declarator** `bINSERT = m_pDummyItem->sRandomBox.INSERT ( sid, fPercent )`
- [L470](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L470) **if_statement** `if ( bINSERT )`
- [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L471) **call_expression** `InitBoxR()`


### CPageEdit2::InitPetSkin — [L474–500](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L474-L500)

`void CPageEdit2::InitPetSkin()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L476) **call_expression** `m_listPetSkin.DeleteAllItems()`
- [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L477) **call_expression** `m_listPetSkin.SetRedraw( FALSE )`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L479) **call_expression** `m_pDummyItem->sPetSkinPack.vecPetSkinData.size()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L479) **cast_expression** `(int)m_pDummyItem->sPetSkinPack.vecPetSkinData.size()`
- [L479](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L479) **init_declarator** `nSize = (int)m_pDummyItem->sPetSkinPack.vecPetSkinData.size()`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L480) **binary_expression** `i < nSize`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L480) **for_statement** `for ( int i = 0; i < nSize; i++ )`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L480) **init_declarator** `i = 0`
- [L480](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L480) **update_expression** `i++`
- [L482](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L482) **init_declarator** `sPetSkinPack = m_pDummyItem->sPetSkinPack.vecPetSkinData[i]`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L483) **call_expression** `GLCrowDataMan::GetInstance()`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L483) **call_expression** `GLCrowDataMan::GetInstance().GetCrowData ( sPetSkinPack.sMobID )`
- [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L483) **init_declarator** `pCrowData = GLCrowDataMan::GetInstance().GetCrowData ( sPetSkinPack.sMobID )`
- [L485](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L485) **init_declarator** `strNAME = "<string>"`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L486) **assignment_expression** `strNAME = pCrowData->GetName()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L486) **call_expression** `pCrowData->GetName()`
- [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L486) **if_statement** `if ( pCrowData )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488) **call_expression** `_HLIB::cstring_dword( i )`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488) **call_expression** `_HLIB::cstring_dword( i ).GetString()`
- [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488) **call_expression** `m_listPetSkin.InsertItem( i, _HLIB::cstring_dword( i ).GetString() )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489) **call_expression** `_HLIB::cstringformat( "<string>", strNAME.c_str(), sPetSkinPack.sMobID.wMainID, sPetSkinPack.sMobID.wSubID )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489) **call_expression** `_HLIB::cstringformat( "<string>", strNAME.c_str(), sPetSkinPack.sMobID.wMainID, sPetSkinPack.sMobID.wSubID ).GetString()`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489) **call_expression** `m_listPetSkin.SetItemText( i, 1, _HLIB::cstringformat( "<string>", strNAME.c_str(), sPetSkinPack.sMobID.wMainID, sPetSkinPack.sMobID.wSubID ).GetString() )`
- [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489) **call_expression** `strNAME.c_str()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490) **call_expression** `_HLIB::cstring_floatg( sPetSkinPack.fScale )`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490) **call_expression** `_HLIB::cstring_floatg( sPetSkinPack.fScale ).GetString()`
- [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490) **call_expression** `m_listPetSkin.SetItemText( i, 2, _HLIB::cstring_floatg( sPetSkinPack.fScale ).GetString() )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491) **call_expression** `_HLIB::cstring_floatg( sPetSkinPack.fRate )`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491) **call_expression** `_HLIB::cstring_floatg( sPetSkinPack.fRate ).GetString()`
- [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491) **call_expression** `m_listPetSkin.SetItemText( i, 3, _HLIB::cstring_floatg( sPetSkinPack.fRate ).GetString() )`
- [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L494) **call_expression** `m_listPetSkin.SetRedraw( TRUE )`
- [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L496) **call_expression** `SetWin_Num_int( this, IDC_EDIT_PS_MID, 65535 )`
- [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L497) **call_expression** `SetWin_Num_int( this, IDC_EDIT_PS_SID, 65535 )`
- [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L498) **call_expression** `SetWin_Num_float( this, IDC_EDIT_PS_RATE, 1.0f )`
- [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L499) **call_expression** `SetWin_Num_float( this, IDC_EDIT_PS_SCALE, 1.0f )`


### CPageEdit2::OnBnClickedButtonPsInsert — [L502–518](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L502-L518)

`void CPageEdit2::OnBnClickedButtonPsInsert()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L504) **call_expression** `GetWin_Num_int( this, IDC_EDIT_PS_MID )`
- [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L504) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_PS_MID )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L505) **call_expression** `GetWin_Num_int( this, IDC_EDIT_PS_SID )`
- [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L505) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_PS_SID )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L506) **call_expression** `GetWin_Num_float( this, IDC_EDIT_PS_RATE )`
- [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L506) **init_declarator** `fRATE = GetWin_Num_float( this, IDC_EDIT_PS_RATE )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L507) **call_expression** `GetWin_Num_float( this, IDC_EDIT_PS_SCALE )`
- [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L507) **init_declarator** `fSCALE = GetWin_Num_float( this, IDC_EDIT_PS_SCALE )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L509) **binary_expression** `wMID >= 65535`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L509) **if_statement** `if ( wMID >= 65535 )`
- [L509](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L509) **return_statement** `return;`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L510) **binary_expression** `wSID >= 65535`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L510) **if_statement** `if ( wSID >= 65535 )`
- [L510](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L510) **return_statement** `return;`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L512) **call_expression** `SNATIVEID( wMID, wSID )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L512) **call_expression** `m_pDummyItem->sPetSkinPack.INSERT( SNATIVEID( wMID, wSID ), fRATE, fSCALE )`
- [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L512) **init_declarator** `bINSERT = m_pDummyItem->sPetSkinPack.INSERT( SNATIVEID( wMID, wSID ), fRATE, fSCALE )`
- [L514](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L514) **if_statement** `if ( bINSERT )`
- [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L515) **call_expression** `InitPetSkin()`
- [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L517) **call_expression** `MessageBox( "<string>" )`


### CPageEdit2::OnBnClickedButtonPsAdd — [L520–536](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L520-L536)

`void CPageEdit2::OnBnClickedButtonPsAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L523) **binary_expression** `Dlg.DoModal() == IDOK`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L523) **call_expression** `Dlg.DoModal()`
- [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L523) **if_statement** `if ( Dlg.DoModal() == IDOK )`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L525) **call_expression** `Dlg.m_vecSELECTED.begin()`
- [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L525) **init_declarator** `iter = Dlg.m_vecSELECTED.begin()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L526) **binary_expression** `iter != Dlg.m_vecSELECTED.end()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L526) **call_expression** `Dlg.m_vecSELECTED.end()`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L526) **for_statement** `for( ; iter != Dlg.m_vecSELECTED.end(); ++iter )`
- [L526](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L526) **update_expression** `++iter`
- [L528](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L528) **init_declarator** `sDATA = *iter`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L529) **call_expression** `m_pDummyItem->sPetSkinPack.INSERT ( sDATA.sMobID, sDATA.fRate, sDATA.fScale )`
- [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L529) **init_declarator** `bINSERT = m_pDummyItem->sPetSkinPack.INSERT ( sDATA.sMobID, sDATA.fRate, sDATA.fScale )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L530) **if_statement** `if ( !bINSERT )`
- [L530](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L530) **unary_expression** `!bINSERT`
- [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L531) **call_expression** `MessageBox( "<string>" )`
- [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L534) **call_expression** `InitPetSkin()`


### CPageEdit2::OnBnClickedButtonPsDel — [L538–544](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L538-L544)

`void CPageEdit2::OnBnClickedButtonPsDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L540) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L540) **call_expression** `m_listPetSkin.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L540) **init_declarator** `nSelect = m_listPetSkin.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L541) **binary_expression** `nSelect == -1`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L541) **if_statement** `if( nSelect == -1 )`
- [L541](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L541) **return_statement** `return;`
- [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L542) **call_expression** `m_pDummyItem->sPetSkinPack.DEL( nSelect )`
- [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L543) **call_expression** `InitPetSkin()`


### CPageEdit2::InitRVCard — [L547–559](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L547-L559)

`void CPageEdit2::InitRVCard()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L549) **call_expression** `m_listRVCardSet.DeleteAllItems()`
- [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L550) **call_expression** `m_listRVCardSet.SetRedraw( FALSE )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L552) **binary_expression** `i < SUIT_NSIZE`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L552) **for_statement** `for ( int i = 0; i < SUIT_NSIZE; i++ )`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L552) **init_declarator** `i = 0`
- [L552](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L552) **update_expression** `i++`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L554) **call_expression** `COMMENT::ITEMSUIT[i].c_str()`
- [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L554) **call_expression** `m_listRVCardSet.InsertItem( i, COMMENT::ITEMSUIT[i].c_str() )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555) **call_expression** `_HLIB::cstringformat("<string>", m_pDummyItem->sRvCard.bUseSuit[i] )`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555) **call_expression** `_HLIB::cstringformat("<string>", m_pDummyItem->sRvCard.bUseSuit[i] ).GetString()`
- [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555) **call_expression** `m_listRVCardSet.SetItemText( i, 1, _HLIB::cstringformat("<string>", m_pDummyItem->sRvCard.bUseSuit[i] ).GetString() )`
- [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L558) **call_expression** `m_listRVCardSet.SetRedraw( TRUE )`


### CPageEdit2::OnBnClickedButtonRvcardSet — [L562–568](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L562-L568)

`void CPageEdit2::OnBnClickedButtonRvcardSet()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L564) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L564) **call_expression** `m_listRVCardSet.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L564) **init_declarator** `nSelect = m_listRVCardSet.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L565) **binary_expression** `nSelect == -1`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L565) **if_statement** `if( nSelect == -1 )`
- [L565](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L565) **return_statement** `return;`
- [L566](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L566) **assignment_expression** `m_pDummyItem->sRvCard.bUseSuit[nSelect] = TRUE`
- [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L567) **call_expression** `InitRVCard()`


### CPageEdit2::OnBnClickedButtonRvcardDel — [L571–577](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L571-L577)

`void CPageEdit2::OnBnClickedButtonRvcardDel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L573) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L573) **call_expression** `m_listRVCardSet.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L573) **init_declarator** `nSelect = m_listRVCardSet.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L574) **binary_expression** `nSelect == -1`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L574) **if_statement** `if( nSelect == -1 )`
- [L574](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L574) **return_statement** `return;`
- [L575](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L575) **assignment_expression** `m_pDummyItem->sRvCard.bUseSuit[nSelect] = FALSE`
- [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L576) **call_expression** `InitRVCard()`


### CPageEdit2::OnBnClickedButtonWrapperBox — [L579–590](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L579-L590)

`void CPageEdit2::OnBnClickedButtonWrapperBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L583) **binary_expression** `dlg.DoModal() == IDOK`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L583) **call_expression** `dlg.DoModal()`
- [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L583) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L585](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L585) **init_declarator** `sID = dlg.m_SELECTED`
- [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L586) **call_expression** `SetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_MID, sID.wMainID )`
- [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L587) **call_expression** `SetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_SID, sID.wSubID )`
- [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L588) **call_expression** `CheckWrapperBox()`


### CPageEdit2::OnEnChangeEditWrapperBoxMid — [L592–596](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L592-L596)

`void CPageEdit2::OnEnChangeEditWrapperBoxMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L595) **call_expression** `CheckWrapperBox()`


### CPageEdit2::OnEnChangeEditWrapperBoxSid — [L598–602](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L598-L602)

`void CPageEdit2::OnEnChangeEditWrapperBoxSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L601) **call_expression** `CheckWrapperBox()`


### CPageEdit2::CheckWrapperBox — [L605–612](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L605-L612)

`void CPageEdit2::CheckWrapperBox()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L607) **call_expression** `GetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_MID )`
- [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L607) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_MID )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L608) **call_expression** `GetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_SID )`
- [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L608) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_WRAPPER_BOX_SID )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L610) **call_expression** `GLItemMan::GetInstance()`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L610) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L610) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L611) **call_expression** `SetWin_Text( this, IDC_EDIT_WRAPPER_BOX_NAME, pITEM? pITEM->GetName() : "<string>" )`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L611) **call_expression** `pITEM->GetName()`
- [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L611) **conditional_expression** `pITEM? pITEM->GetName() : "<string>"`


## Global, member initializer and inline expression evidence
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L26) **call_expression** `IMPLEMENT_DYNAMIC(CPageEdit2, CPropertyPage)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L56) **call_expression** `BEGIN_MESSAGE_MAP(CPageEdit2, CPropertyPage)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_SAVE, OnBnClickedButtonPageSave)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_CANCEL, OnBnClickedButtonPageCancel)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_BACK, OnBnClickedButtonPageBack)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L60) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_BLOW_TYPE, OnCbnSelchangeComboBlowType)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L61) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_QUESTION_TYPE, OnCbnSelchangeComboQuestionType)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L62) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_DRUG_TYPE,OnCbnSelchangeComboDrugType)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_UP, OnBnClickedButtonBoxUp)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_DOWN, OnBnClickedButtonBoxDown)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_DEL, OnBnClickedButtonBoxDel)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_INSERT, OnBnClickedButtonBoxInsert)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_ADD, OnBnClickedButtonBoxAdd)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_ADD2, OnBnClickedButtonBoxAdd2)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L69) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_DEL2, OnBnClickedButtonBoxDel2)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L70) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_UP2, OnBnClickedButtonBoxUp2)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L71) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_DOWN2, OnBnClickedButtonBoxDown2)`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L72) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_BOX_INSERT2, OnBnClickedButtonBoxInsert2)`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L73) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PS_INSERT, OnBnClickedButtonPsInsert)`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L74) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PS_ADD, OnBnClickedButtonPsAdd)`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L75) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PS_DEL, OnBnClickedButtonPsDel)`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L76) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RVCARD_SET, OnBnClickedButtonRvcardSet)`
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L77) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RVCARD_DEL, OnBnClickedButtonRvcardDel)`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L78) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_WRAPPER_BOX, OnBnClickedButtonWrapperBox)`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L79) **call_expression** `ON_EN_CHANGE(IDC_EDIT_WRAPPER_BOX_MID, OnEnChangeEditWrapperBoxMid)`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L80) **call_expression** `ON_EN_CHANGE(IDC_EDIT_WRAPPER_BOX_SID, OnEnChangeEditWrapperBoxSid)`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L81) **call_expression** `END_MESSAGE_MAP()`


## Call-name cross-reference candidates
- [`ActivePageEdit1`](../../symbols/c0.md#sym-c03f0b242fdc594f79d309da2e1521641d0adf30): [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L175)
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L157), [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L164)
- [`AddString`](../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L267), [L391](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L391)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L56)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L88)
- [`CheckWrapperBox`](../../symbols/25.md#sym-257bb6c4636e757eca37b7e833180ae5e8a37d5c): [L588](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L588), [L595](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L595), [L601](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L601)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L34)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L52)
- [`DEL`](../../symbols/4d.md#sym-4d017cb3dcf43d965d38a31c9ad97cefabc893fb): [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L314), [L425](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L425), [L542](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L542)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L120), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L134)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L149), [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L169)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L121), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L135)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L476](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L476), [L549](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L549)
- [`DeleteString`](../../symbols/67.md#sym-6708dace3e0bf8b60c0bcdb41bb499d1091b75a9): [L315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L315), [L426](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L426)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L48)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L358), [L405](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L405), [L523](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L523), [L583](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L583)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L81)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L265), [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L389)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L96), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L115)
- [`GetCount`](../../symbols/81.md#sym-815299f7f5ebb4caa67d646212dcf8f0612c1862): [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L282), [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L297), [L433](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L433), [L449](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L449)
- [`GetCrowData`](../../symbols/48.md#sym-4899c8eaaa0a153aa83a0f7528067047e2842bfb): [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L483)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L281), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L296), [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L311), [L422](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L422), [L432](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L432), [L448](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L448)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L154), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L173), [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L264), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L335), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L345), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L388), [L483](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L483), [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L610)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L264), [L335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L335), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L345), [L388](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L388), [L610](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L610)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L313)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L265](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L265), [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L389), [L486](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L486), [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L611)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L540](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L540), [L564](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L564), [L573](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L573)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L186), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L211), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L240)
- [`GetWin_Num_float`](../../symbols/cc.md#sym-cc4e7b4f9937d96f0159c294ffe0374c707b0d81): [L467](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L467), [L506](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L506), [L507](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L507)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L322), [L323](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L323), [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L324), [L325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L325), [L465](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L465), [L466](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L466), [L504](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L504), [L505](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L505), [L607](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L607), [L608](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L608)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L26)
- [`INSERT`](../../symbols/c2.md#sym-c20ea07e32d25c072a65368c234d6f5a88f4521a): [L337](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L337), [L348](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L348), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L365), [L412](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L412), [L469](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L469), [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L512), [L529](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L529)
- [`InitBlow`](../../symbols/0a.md#sym-0a69dd1e33ebcfe7951711731c24d7f28cfe8e67): [L181](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L181)
- [`InitBox`](../../symbols/cc.md#sym-cc9b52c956318150e7f3b5c3623d704c60ba1384): [L290](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L290), [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L305), [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L316), [L341](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L341), [L350](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L350), [L369](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L369)
- [`InitBoxR`](../../symbols/77.md#sym-77886b74b9bfa6310b876673dcc56c5a968b7ffd): [L416](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L416), [L427](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L427), [L442](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L442), [L458](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L458), [L471](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L471)
- [`InitDrug`](../../symbols/e8.md#sym-e8877385d8688ca9d0ceb4277b1689ed0b6d07c7): [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L235)
- [`InitPetSkin`](../../symbols/3f.md#sym-3fdc4187e83de66c4a40da1046df81477f34323a): [L515](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L515), [L534](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L534), [L543](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L543)
- [`InitQuestion`](../../symbols/3c.md#sym-3c1bc672ee2f1b3d39fa14fd9135038b00da42bd): [L206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L206)
- [`InitRVCard`](../../symbols/bf.md#sym-bf9d7861cddd17d04c3e5ed92a08b7cde7b1c2cb): [L567](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L567), [L576](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L576)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L110), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L117)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L154), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L173), [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L554)
- [`MessageBox`](../../symbols/dc.md#sym-dcbea27ed35025722528288ef19aae08b4695f52): [L517](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L517), [L531](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L531)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L59), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L70), [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L71), [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L72), [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L73), [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L74), [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L75), [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L76), [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L77), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L78)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L62)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L80)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L87)
- [`ResetContent`](../../symbols/92.md#sym-9235182036c86bc068ec44cfcb96bcd5e8817225): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L254), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L375)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L43)
- [`SNATIVEID`](../../symbols/19.md#sym-1992071419831cac80fa22cc914bc36c8585bc12): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L261), [L385](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L385), [L512](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L512)
- [`SetCurSel`](../../symbols/e6.md#sym-e6e0dce8d67e674ebdec92eb17f2c56738706126): [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L291), [L306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L306), [L443](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L443), [L459](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L459)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L95), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L114)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L268), [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L392)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489), [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L255), [L271](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L271), [L376](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L376), [L395](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L395), [L477](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L477), [L494](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L494), [L550](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L550), [L558](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L558)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L195), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L196), [L197](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L197), [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L198), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L223), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L224), [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L225), [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L226), [L242](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L242), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L243), [L244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L244), [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L245), [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L246), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L247), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L248), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L249)
- [`SetWin_Num_float`](../../symbols/ad.md#sym-adf78649ed0c37645f3ca41170af0d08de712470): [L399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L399), [L498](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L498), [L499](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L499)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L273), [L274](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L274), [L275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L275), [L276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L276), [L397](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L397), [L398](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L398), [L496](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L496), [L497](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L497), [L586](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L586), [L587](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L587)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L200), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L201), [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L228), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L229), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L230), [L611](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L611)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L361](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L361), [L378](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L378), [L408](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L408), [L525](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L525)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L190), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L191), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L192), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L193), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L218), [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L219), [L220](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L220), [L221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L221), [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489), [L554](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L554)
- [`cstring_dword`](../../symbols/14.md#sym-14fc62cb8fc04c2a166ff8fd21077d3b07c9de4b): [L488](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L488)
- [`cstring_floatg`](../../symbols/cd.md#sym-cdecc4bf1ee2ea91fa396ee409520eaa05a970f2): [L490](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L490), [L491](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L491)
- [`cstringformat`](../../symbols/39.md#sym-396fe8656559ed12cdd58537a5722d82f337a491): [L489](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L489), [L555](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorItem/PageEdit2.cpp#L555)
