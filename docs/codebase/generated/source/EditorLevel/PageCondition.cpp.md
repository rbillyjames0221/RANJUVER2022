# RanSource/EditorLevel/PageCondition.cpp

Source: [RanSource/EditorLevel/PageCondition.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp)

- Encoding: `utf-8-sig`; lines: 404
- Parsed function definitions: 33; syntax errors: 0
- Project membership: [RanSource/EditorLevel/EditorLevel.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorLevel/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L5) `EditorLevel.h` — relative-exact: [RanSource/EditorLevel/EditorLevel.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/EditorLevel.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L6) `PageCondition.h` — relative-exact: [RanSource/EditorLevel/PageCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorLevel/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/SheetWithTab.h)
- [L8](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L8) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L9) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L10) `GLItem.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItem.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L11) `GLSkill.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLSkill.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L12) `GLQuest.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuest.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L13) `GLQuestMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLQuestMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLQuestMan.h)
- [L14](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L14) `DlgFindItem.h` — relative-exact: [RanSource/EditorLevel/DlgFindItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindItem.h)
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L16) `DlgFindSkill.h` — relative-exact: [RanSource/EditorLevel/DlgFindSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindSkill.h)
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L17) `DlgFindQuest.h` — relative-exact: [RanSource/EditorLevel/DlgFindQuest.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/DlgFindQuest.h)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L18) `.\pagecondition.h` — relative-casefold: [RanSource/EditorLevel/PageCondition.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.h)

## Function list
- [L24–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L24-L32) `CPageCondition::CPageCondition(LOGFONT logfont) : CPropertyPage(CPageCondition::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL )` → [`CPageCondition`](../../symbols/bb.md#sym-bb843120cbee8a921bb41d94b001352056638f5a)
- [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L34-L37) `CPageCondition::~CPageCondition()` → [`~CPageCondition`](../../symbols/54.md#sym-54b2a84f100bcab61c08d418f9e77b6d183d6e18)
- [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L39-L42) `void CPageCondition::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L72–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L72-L87) `BOOL CPageCondition::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L89–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L89-L93) `void CPageCondition::DataSet( GLLandMan* pLand )` → [`DataSet`](../../symbols/ff.md#sym-ffd5f4ff1bd06cb7e6a320cf42d7c6904aa8bec8)
- [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L95-L98) `void CPageCondition::ResetEditor()` → [`ResetEditor`](../../symbols/1e.md#sym-1ee4fba86bf4215d8f51b2cb97dd3fb4ab288c9d)
- [L100–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L100-L127) `void CPageCondition::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L129–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L129-L206) `BOOL CPageCondition::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L208–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L208-L219) `void CPageCondition::ShowItemName()` → [`ShowItemName`](../../symbols/5b.md#sym-5bc1db7c40a61bf406efc16da9a8b84425fd5af6)
- [L221–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L221-L232) `void CPageCondition::ShowSkillName()` → [`ShowSkillName`](../../symbols/fc.md#sym-fcbf14997a5995267910e238c4514a2f05ffbcb6)
- [L234–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L234-L244) `void CPageCondition::ShowQuestName( int nID_IN, int nID_OUT )` → [`ShowQuestName`](../../symbols/2f.md#sym-2f0f66a81b55eca4e9f975e91a2e83f7c9d1e774)
- [L246–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L246-L248) `void CPageCondition::OnBnClickedButtonReqlevel()` → [`OnBnClickedButtonReqlevel`](../../symbols/22.md#sym-22e5f88813e856c52d812553a588e6fe55b91bcb)
- [L250–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L250-L262) `void CPageCondition::OnBnClickedButtonReqitem()` → [`OnBnClickedButtonReqitem`](../../symbols/ad.md#sym-ad613c2a590a5bdb0df2435ad564e2ec631c640e)
- [L264–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L264-L276) `void CPageCondition::OnBnClickedButtonReqskill()` → [`OnBnClickedButtonReqskill`](../../symbols/1b.md#sym-1b4be1d038115291bd02df7d3c350903b7c93521)
- [L278–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L278-L289) `void CPageCondition::OnBnClickedButtonReqcomquest()` → [`OnBnClickedButtonReqcomquest`](../../symbols/d8.md#sym-d80d0cf26bd5fdcba3d6169ba79d48d6a862b6a2)
- [L291–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L291-L302) `void CPageCondition::OnBnClickedButtonReqactquest()` → [`OnBnClickedButtonReqactquest`](../../symbols/7b.md#sym-7b0129450065ede1d1009a24f3185930f08e1a3f)
- [L304–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L304-L306) `void CPageCondition::OnBnClickedButtonReqlife()` → [`OnBnClickedButtonReqlife`](../../symbols/bc.md#sym-bc4a0b96af649281d60ab1631ad19d830cc21f9a)
- [L308–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L308-L310) `void CPageCondition::OnBnClickedButtonReqbright()` → [`OnBnClickedButtonReqbright`](../../symbols/9a.md#sym-9a22586d9669e31b3d95d751aedf66481ba8b69f)
- [L312–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L312-L315) `void CPageCondition::OnEnChangeEditReqitemMid()` → [`OnEnChangeEditReqitemMid`](../../symbols/81.md#sym-8105aa76e2283bc7db818bb903004bfa10943265)
- [L317–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L317-L320) `void CPageCondition::OnEnChangeEditReqitemSid()` → [`OnEnChangeEditReqitemSid`](../../symbols/1a.md#sym-1a46835ed5672a2b4c76c089c9fa03007d387db6)
- [L322–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L322-L325) `void CPageCondition::OnEnChangeEditReqskillMid()` → [`OnEnChangeEditReqskillMid`](../../symbols/ee.md#sym-ee996b763d525563042b066244a021ca69be2c2d)
- [L327–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L327-L330) `void CPageCondition::OnEnChangeEditReqskillSid()` → [`OnEnChangeEditReqskillSid`](../../symbols/05.md#sym-059c9a617bdeb0fec593ce5968731abc848141a7)
- [L332–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L332-L335) `void CPageCondition::OnEnChangeEditReqcomquestid()` → [`OnEnChangeEditReqcomquestid`](../../symbols/83.md#sym-83b9181e88cf781a31cde2504dbb21a94c7c6a86)
- [L337–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L337-L340) `void CPageCondition::OnEnChangeEditReqactquestid()` → [`OnEnChangeEditReqactquestid`](../../symbols/1b.md#sym-1b2d7bd1186a2b6956d88b4cffd45f624d5402a3)
- [L342–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L342-L347) `void CPageCondition::OnBnClickedButtonReqitemRemove()` → [`OnBnClickedButtonReqitemRemove`](../../symbols/c3.md#sym-c3fc03ded9a97815be78e3dfb119e3a68263a1f3)
- [L349–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L349-L354) `void CPageCondition::OnBnClickedButtonReqskillRemove()` → [`OnBnClickedButtonReqskillRemove`](../../symbols/86.md#sym-862985861f2d77a43fc6843b9b061cc1e21f0e85)
- [L356–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L356-L360) `void CPageCondition::OnBnClickedButtonReqcomquestRemove()` → [`OnBnClickedButtonReqcomquestRemove`](../../symbols/bd.md#sym-bd8fdc28e1cf81b18e1fb5e795b15be8600fa208)
- [L362–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L362-L366) `void CPageCondition::OnBnClickedButtonReqactquestRemove()` → [`OnBnClickedButtonReqactquestRemove`](../../symbols/76.md#sym-76ceb01890218e9c444d3b9af5075b576409bfb6)
- [L368–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L368-L377) `void CPageCondition::OnBnClickedButtonSave()` → [`OnBnClickedButtonSave`](../../symbols/db.md#sym-dbae0ed1b541f34592f8728bdb45a565f9018d08)
- [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L379-L383) `void CPageCondition::OnBnClickedButtonClose()` → [`OnBnClickedButtonClose`](../../symbols/e5.md#sym-e5e5e5ee131d9b5b8c20c6ddb1f136ef7726fb60)
- [L385–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L385-L394) `void CPageCondition::OnBnClickedButtonReset()` → [`OnBnClickedButtonReset`](../../symbols/e3.md#sym-e32f979173041e61309c670d8ca1c7d44b61f340)
- [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L396-L399) `void CPageCondition::OnBnClickedButtonReqActP()` → [`OnBnClickedButtonReqActP`](../../symbols/53.md#sym-535af0ae22b7f4f39e74f7c45b02e85224ce474f)
- [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L401-L404) `void CPageCondition::OnBnClickedButtonReqConP()` → [`OnBnClickedButtonReqConP`](../../symbols/e1.md#sym-e1e4954bfcd2225e705010f0f022e567b57d22ba)

### CPageCondition::CPageCondition — [L24–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L24-L32)

`CPageCondition::CPageCondition(LOGFONT logfont) : CPropertyPage(CPageCondition::IDD) , m_pFont ( NULL ) , m_pGLLand( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L29) **assignment_expression** `m_bDlgInit = FALSE`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L30) **assignment_expression** `m_pFont = new CFont()`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L30) **new_expression** `new CFont()`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L31) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`

### CPageCondition::~CPageCondition — [L34–37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L34-L37)

`CPageCondition::~CPageCondition()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L36) **call_expression** `SAFE_DELETE ( m_pFont )`

### CPageCondition::DoDataExchange — [L39–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L39-L42)

`void CPageCondition::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L41) **call_expression** `CPropertyPage::DoDataExchange(pDX)`

### CPageCondition::OnInitDialog — [L72–87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L72-L87)

`BOOL CPageCondition::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L74) **call_expression** `CPropertyPage::OnInitDialog()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L75) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L76) **assignment_expression** `m_bDlgInit = TRUE`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L78) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_REQLEVEL, COMMENT::CDT_SIGN, EMSIGN_SIZE )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L79) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_REQLIFE, COMMENT::CDT_SIGN, EMSIGN_SIZE )`
- [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L80) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_REQBRIGHT, COMMENT::CDT_SIGN, EMSIGN_SIZE )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L83) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_REQ_ACT_P, COMMENT::CDT_SIGN, EMSIGN_SIZE )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L84) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_REQ_CON_P, COMMENT::CDT_SIGN, EMSIGN_SIZE )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L86) **return_statement** `return TRUE;`

### CPageCondition::DataSet — [L89–93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L89-L93)

`void CPageCondition::DataSet( GLLandMan* pLand )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L91) **assignment_expression** `m_pGLLand = pLand`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L92) **call_expression** `DataShow()`

### CPageCondition::ResetEditor — [L95–98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L95-L98)

`void CPageCondition::ResetEditor()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L97) **assignment_expression** `m_pGLLand = NULL`

### CPageCondition::DataShow — [L100–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L100-L127)

`void CPageCondition::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L102) **if_statement** `if ( !m_pGLLand )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L102) **return_statement** `return;`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L102) **unary_expression** `!m_pGLLand`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L104) **call_expression** `m_pGLLand->GetLevelRequire()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L104) **init_declarator** `* pREQ = m_pGLLand->GetLevelRequire()`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L105) **if_statement** `if ( !pREQ )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L105) **return_statement** `return;`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L105) **unary_expression** `!pREQ`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L107) **call_expression** `COMMENT::CDT_SIGN[pREQ->m_signLevel].c_str()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L107) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_REQLEVEL, COMMENT::CDT_SIGN[pREQ->m_signLevel].c_str() )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L108) **call_expression** `COMMENT::CDT_SIGN[pREQ->m_signLiving].c_str()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L108) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_REQLIFE, COMMENT::CDT_SIGN[pREQ->m_signLiving].c_str() )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L109) **call_expression** `COMMENT::CDT_SIGN[pREQ->m_signBright].c_str()`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L109) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_REQBRIGHT, COMMENT::CDT_SIGN[pREQ->m_signBright].c_str() )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L110) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQLEVEL_LOW, pREQ->m_wLevel )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L111) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQLEVEL_HIGH, pREQ->m_wLevel2 )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L112) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_MID, pREQ->m_sItemID.wMainID )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L113) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_SID, pREQ->m_sItemID.wSubID )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L114) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_MID, pREQ->m_sSkillID.wMainID )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L115) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_SID, pREQ->m_sSkillID.wSubID )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L116) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQCOMQUESTID, pREQ->m_sComQuestID.dwID )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L117) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQACTQUESTID, pREQ->m_sActQuestID.dwID )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L118) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQLIFE, pREQ->m_nLiving )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L119) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQBRIGHT, pREQ->m_nBright )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L120) **call_expression** `SetWin_Check( this, IDC_CHECK_PARTYMEMBER, pREQ->m_bPartyMbr )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L123) **call_expression** `COMMENT::CDT_SIGN[pREQ->m_signActivityPoint].c_str()`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L123) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_REQ_ACT_P, COMMENT::CDT_SIGN[pREQ->m_signActivityPoint].c_str() )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L124) **call_expression** `COMMENT::CDT_SIGN[pREQ->m_signContributionPoint].c_str()`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L124) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_REQ_CON_P, COMMENT::CDT_SIGN[pREQ->m_signContributionPoint].c_str() )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L125) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQ_ACT_P, pREQ->m_dwActivityPoint )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L126) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQ_CON_P, pREQ->m_dwContributionPoint )`

### CPageCondition::DataSave — [L129–206](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L129-L206)

`BOOL CPageCondition::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L131) **if_statement** `if ( !m_pGLLand )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L131) **return_statement** `return FALSE;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L131) **unary_expression** `!m_pGLLand`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L133) **call_expression** `m_pGLLand->GetLevelRequire()`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L133) **init_declarator** `* pREQ = m_pGLLand->GetLevelRequire()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L134) **if_statement** `if ( !pREQ )`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L134) **return_statement** `return FALSE;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L134) **unary_expression** `!pREQ`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L136) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQITEM_MID )`
- [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L136) **init_declarator** `wITEMMID = GetWin_Num_int( this, IDC_EDIT_REQITEM_MID )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L137) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQITEM_SID )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L137) **init_declarator** `wITEMSID = GetWin_Num_int( this, IDC_EDIT_REQITEM_SID )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L138) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L138) **init_declarator** `wSKILLMID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L139) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L139) **init_declarator** `wSKILLSID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L140) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQCOMQUESTID )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L140) **init_declarator** `dwCOMQUESTID = GetWin_Num_int( this, IDC_EDIT_REQCOMQUESTID )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L141) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQACTQUESTID )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L141) **init_declarator** `dwACTQUESTID = GetWin_Num_int( this, IDC_EDIT_REQACTQUESTID )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L143) **binary_expression** `wITEMMID != SNATIVEID::ID_NULL`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L143) **binary_expression** `wITEMMID != SNATIVEID::ID_NULL && wITEMSID != SNATIVEID::ID_NULL`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L143) **binary_expression** `wITEMSID != SNATIVEID::ID_NULL`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L143) **if_statement** `if ( wITEMMID != SNATIVEID::ID_NULL && wITEMSID != SNATIVEID::ID_NULL )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L145) **call_expression** `GLItemMan::GetInstance()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L145) **call_expression** `GLItemMan::GetInstance().GetItem( wITEMMID, wITEMSID )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L145) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wITEMMID, wITEMSID )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L146) **if_statement** `if( !pITEM )`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L146) **unary_expression** `!pITEM`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L148) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", wITEMMID, wITEMSID )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L148) **call_expression** `GetSafeHwnd()`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L149) **return_statement** `return FALSE;`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L153) **binary_expression** `wSKILLMID != SNATIVEID::ID_NULL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L153) **binary_expression** `wSKILLMID != SNATIVEID::ID_NULL && wSKILLSID != SNATIVEID::ID_NULL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L153) **binary_expression** `wSKILLSID != SNATIVEID::ID_NULL`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L153) **if_statement** `if ( wSKILLMID != SNATIVEID::ID_NULL && wSKILLSID != SNATIVEID::ID_NULL )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L155) **call_expression** `GLSkillMan::GetInstance()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L155) **call_expression** `GLSkillMan::GetInstance().GetData( wSKILLMID, wSKILLSID )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L155) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wSKILLMID, wSKILLSID )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L156) **if_statement** `if( !pSKILL )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L156) **unary_expression** `!pSKILL`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L158) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", wSKILLMID, wSKILLSID )`
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L158) **call_expression** `GetSafeHwnd()`
- [L159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L159) **return_statement** `return FALSE;`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L163) **binary_expression** `dwCOMQUESTID != NATIVEID_NULL().dwID`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L163) **call_expression** `NATIVEID_NULL()`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L163) **if_statement** `if ( dwCOMQUESTID != NATIVEID_NULL().dwID )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L165) **call_expression** `GLQuestMan::GetInstance()`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L165) **call_expression** `GLQuestMan::GetInstance().Find( dwCOMQUESTID )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L165) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find( dwCOMQUESTID )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L166) **if_statement** `if ( !pQUEST )`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L166) **unary_expression** `!pQUEST`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L168) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", dwCOMQUESTID )`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L168) **call_expression** `GetSafeHwnd()`
- [L169](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L169) **return_statement** `return FALSE;`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L173) **binary_expression** `dwACTQUESTID != NATIVEID_NULL().dwID`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L173) **call_expression** `NATIVEID_NULL()`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L173) **if_statement** `if ( dwACTQUESTID != NATIVEID_NULL().dwID )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L175) **call_expression** `GLQuestMan::GetInstance()`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L175) **call_expression** `GLQuestMan::GetInstance().Find( dwACTQUESTID )`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L175) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find( dwACTQUESTID )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L176) **if_statement** `if ( !pQUEST )`
- [L176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L176) **unary_expression** `!pQUEST`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L178) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", dwACTQUESTID )`
- [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L178) **call_expression** `GetSafeHwnd()`
- [L179](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L179) **return_statement** `return FALSE;`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L183) **assignment_expression** `pREQ->m_signLevel = static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQLEVEL ) )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L183) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_REQLEVEL )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L183) **call_expression** `static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQLEVEL ) )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L184) **assignment_expression** `pREQ->m_signLiving = static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQLIFE ) )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L184) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_REQLIFE )`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L184) **call_expression** `static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQLIFE ) )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L185) **assignment_expression** `pREQ->m_signBright = static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQBRIGHT ) )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L185) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_REQBRIGHT )`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L185) **call_expression** `static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQBRIGHT ) )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L186) **assignment_expression** `pREQ->m_wLevel = GetWin_Num_int( this, IDC_EDIT_REQLEVEL_LOW )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L186) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQLEVEL_LOW )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L187) **assignment_expression** `pREQ->m_wLevel2 = GetWin_Num_int( this, IDC_EDIT_REQLEVEL_HIGH )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L187) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQLEVEL_HIGH )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L188) **assignment_expression** `pREQ->m_nLiving = GetWin_Num_int( this, IDC_EDIT_REQLIFE )`
- [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L188) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQLIFE )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L189) **assignment_expression** `pREQ->m_nBright = GetWin_Num_int( this, IDC_EDIT_REQBRIGHT )`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L189) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQBRIGHT )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L190) **assignment_expression** `pREQ->m_bPartyMbr = ( GetWin_Check( this, IDC_CHECK_PARTYMEMBER ) == TRUE )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L190) **binary_expression** `GetWin_Check( this, IDC_CHECK_PARTYMEMBER ) == TRUE`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L190) **call_expression** `GetWin_Check( this, IDC_CHECK_PARTYMEMBER )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L193) **assignment_expression** `pREQ->m_signActivityPoint = static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQ_ACT_P ) )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L193) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_REQ_ACT_P )`
- [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L193) **call_expression** `static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQ_ACT_P ) )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L194) **assignment_expression** `pREQ->m_signContributionPoint = static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQ_CON_P ) )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L194) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_REQ_CON_P )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L194) **call_expression** `static_cast<EMCDT_SIGN>( GetWin_Combo_Sel( this, IDC_COMBO_REQ_CON_P ) )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L195) **assignment_expression** `pREQ->m_dwActivityPoint = GetWin_Num_int( this, IDC_EDIT_REQ_ACT_P )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L195) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQ_ACT_P )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L196) **assignment_expression** `pREQ->m_dwContributionPoint = GetWin_Num_int( this, IDC_EDIT_REQ_CON_P )`
- [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L196) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQ_CON_P )`
- [L198](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L198) **assignment_expression** `pREQ->m_sItemID.wMainID = wITEMMID`
- [L199](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L199) **assignment_expression** `pREQ->m_sItemID.wSubID = wITEMSID`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L200) **assignment_expression** `pREQ->m_sSkillID.wMainID = wSKILLMID`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L201) **assignment_expression** `pREQ->m_sSkillID.wSubID = wSKILLSID`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L202) **assignment_expression** `pREQ->m_sComQuestID.dwID = dwCOMQUESTID`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L203) **assignment_expression** `pREQ->m_sActQuestID.dwID = dwACTQUESTID`
- [L205](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L205) **return_statement** `return TRUE;`

### CPageCondition::ShowItemName — [L208–219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L208-L219)

`void CPageCondition::ShowItemName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L210) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQITEM_MID )`
- [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L210) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_REQITEM_MID )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L211) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQITEM_SID )`
- [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L211) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_REQITEM_SID )`
- [L213](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L213) **init_declarator** `strITEMNAME = "<string>"`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L214) **call_expression** `GLItemMan::GetInstance()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L214) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L214) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L215](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L215) **if_statement** `if ( pITEM )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L216) **assignment_expression** `strITEMNAME = pITEM->GetName()`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L216) **call_expression** `pITEM->GetName()`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L218) **call_expression** `SetWin_Text( this, IDC_EDIT_REQITEM_NAME, strITEMNAME.c_str() )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L218) **call_expression** `strITEMNAME.c_str()`

### CPageCondition::ShowSkillName — [L221–232](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L221-L232)

`void CPageCondition::ShowSkillName()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L223) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L223) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_MID )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L224) **call_expression** `GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L224) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_REQSKILL_SID )`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L226) **init_declarator** `strSKILLNAME = "<string>"`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L227) **call_expression** `GLSkillMan::GetInstance()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L227) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L227) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L228](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L228) **if_statement** `if ( pSKILL )`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L229) **assignment_expression** `strSKILLNAME = pSKILL->GetName()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L229) **call_expression** `pSKILL->GetName()`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L231) **call_expression** `SetWin_Text( this, IDC_EDIT_REQSKILL_NAME, strSKILLNAME.c_str() )`
- [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L231) **call_expression** `strSKILLNAME.c_str()`

### CPageCondition::ShowQuestName — [L234–244](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L234-L244)

`void CPageCondition::ShowQuestName( int nID_IN, int nID_OUT )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L236) **call_expression** `GetWin_Num_int( this, nID_IN )`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L236) **init_declarator** `dwID = GetWin_Num_int( this, nID_IN )`
- [L238](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L238) **init_declarator** `strQUESTNAME = "<string>"`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L239) **call_expression** `GLQuestMan::GetInstance()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L239) **call_expression** `GLQuestMan::GetInstance().Find( dwID )`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L239) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find( dwID )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L240) **if_statement** `if ( pQUEST )`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L241) **assignment_expression** `strQUESTNAME = pQUEST->GetTITLE()`
- [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L241) **call_expression** `pQUEST->GetTITLE()`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L243) **call_expression** `SetWin_Text( this, nID_OUT, strQUESTNAME.c_str() )`
- [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L243) **call_expression** `strQUESTNAME.c_str()`

### CPageCondition::OnBnClickedButtonReqlevel — [L246–248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L246-L248)

`void CPageCondition::OnBnClickedButtonReqlevel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageCondition::OnBnClickedButtonReqitem — [L250–262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L250-L262)

`void CPageCondition::OnBnClickedButtonReqitem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L252](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L252) **init_declarator** `dlg( this )`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L253) **binary_expression** `dlg.DoModal() == IDOK`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L253) **call_expression** `dlg.DoModal()`
- [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L253) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L255) **call_expression** `GLItemMan::GetInstance()`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L255) **call_expression** `GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L255) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem( dlg.m_sSELECTED )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L256) **if_statement** `if( pITEM )`
- [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L258) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_MID, pITEM->sBasicOp.sNativeID.wMainID )`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L259) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_SID, pITEM->sBasicOp.sNativeID.wSubID )`

### CPageCondition::OnBnClickedButtonReqskill — [L264–276](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L264-L276)

`void CPageCondition::OnBnClickedButtonReqskill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L266) **init_declarator** `dlg( this )`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L267) **binary_expression** `dlg.DoModal() == IDOK`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L267) **call_expression** `dlg.DoModal()`
- [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L267) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L269) **call_expression** `GLSkillMan::GetInstance()`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L269) **call_expression** `GLSkillMan::GetInstance().GetData( dlg.m_sSELECTED )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L269) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( dlg.m_sSELECTED )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L270) **if_statement** `if( pSKILL )`
- [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L272) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_MID, pSKILL->m_sBASIC.sNATIVEID.wMainID )`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L273) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_SID, pSKILL->m_sBASIC.sNATIVEID.wSubID )`

### CPageCondition::OnBnClickedButtonReqcomquest — [L278–289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L278-L289)

`void CPageCondition::OnBnClickedButtonReqcomquest()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L280) **init_declarator** `dlg( this )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L281) **binary_expression** `dlg.DoModal() == IDOK`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L281) **call_expression** `dlg.DoModal()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L281) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L283) **call_expression** `GLQuestMan::GetInstance()`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L283) **call_expression** `GLQuestMan::GetInstance().Find( dlg.m_sSelected.dwQUESTID )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L283) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find( dlg.m_sSelected.dwQUESTID )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L284) **if_statement** `if ( pQUEST )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L286) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQCOMQUESTID, pQUEST->m_sNID.dwID )`

### CPageCondition::OnBnClickedButtonReqactquest — [L291–302](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L291-L302)

`void CPageCondition::OnBnClickedButtonReqactquest()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L293](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L293) **init_declarator** `dlg( this )`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L294) **binary_expression** `dlg.DoModal() == IDOK`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L294) **call_expression** `dlg.DoModal()`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L294) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L296) **call_expression** `GLQuestMan::GetInstance()`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L296) **call_expression** `GLQuestMan::GetInstance().Find( dlg.m_sSelected.dwQUESTID )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L296) **init_declarator** `* pQUEST = GLQuestMan::GetInstance().Find( dlg.m_sSelected.dwQUESTID )`
- [L297](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L297) **if_statement** `if ( pQUEST )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L299) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQACTQUESTID, pQUEST->m_sNID.dwID )`

### CPageCondition::OnBnClickedButtonReqlife — [L304–306](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L304-L306)

`void CPageCondition::OnBnClickedButtonReqlife()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageCondition::OnBnClickedButtonReqbright — [L308–310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L308-L310)

`void CPageCondition::OnBnClickedButtonReqbright()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageCondition::OnEnChangeEditReqitemMid — [L312–315](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L312-L315)

`void CPageCondition::OnEnChangeEditReqitemMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L314) **call_expression** `ShowItemName()`

### CPageCondition::OnEnChangeEditReqitemSid — [L317–320](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L317-L320)

`void CPageCondition::OnEnChangeEditReqitemSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L319) **call_expression** `ShowItemName()`

### CPageCondition::OnEnChangeEditReqskillMid — [L322–325](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L322-L325)

`void CPageCondition::OnEnChangeEditReqskillMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L324) **call_expression** `ShowSkillName()`

### CPageCondition::OnEnChangeEditReqskillSid — [L327–330](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L327-L330)

`void CPageCondition::OnEnChangeEditReqskillSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L329) **call_expression** `ShowSkillName()`

### CPageCondition::OnEnChangeEditReqcomquestid — [L332–335](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L332-L335)

`void CPageCondition::OnEnChangeEditReqcomquestid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L334) **call_expression** `ShowQuestName( IDC_EDIT_REQCOMQUESTID, IDC_EDIT_REQCOMQUEST_NAME )`

### CPageCondition::OnEnChangeEditReqactquestid — [L337–340](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L337-L340)

`void CPageCondition::OnEnChangeEditReqactquestid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L339) **call_expression** `ShowQuestName( IDC_EDIT_REQACTQUESTID, IDC_EDIT_REQACTQUEST_NAME )`

### CPageCondition::OnBnClickedButtonReqitemRemove — [L342–347](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L342-L347)

`void CPageCondition::OnBnClickedButtonReqitemRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L344](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L344) **init_declarator** `sID( false )`
- [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L345) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_MID, sID.wMainID )`
- [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L346) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQITEM_SID, sID.wSubID )`

### CPageCondition::OnBnClickedButtonReqskillRemove — [L349–354](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L349-L354)

`void CPageCondition::OnBnClickedButtonReqskillRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L351](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L351) **init_declarator** `sID( false )`
- [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L352) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_MID, sID.wMainID )`
- [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L353) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQSKILL_SID, sID.wSubID )`

### CPageCondition::OnBnClickedButtonReqcomquestRemove — [L356–360](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L356-L360)

`void CPageCondition::OnBnClickedButtonReqcomquestRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L358](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L358) **init_declarator** `sID( false )`
- [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L359) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQCOMQUESTID, sID.dwID )`

### CPageCondition::OnBnClickedButtonReqactquestRemove — [L362–366](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L362-L366)

`void CPageCondition::OnBnClickedButtonReqactquestRemove()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L364](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L364) **init_declarator** `sID( false )`
- [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L365) **call_expression** `SetWin_Num_int( this, IDC_EDIT_REQACTQUESTID, sID.dwID )`

### CPageCondition::OnBnClickedButtonSave — [L368–377](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L368-L377)

`void CPageCondition::OnBnClickedButtonSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L370) **call_expression** `DataSave()`
- [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L370) **if_statement** `if ( DataSave() )`
- [L372](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L372) **if_statement** `if ( m_pSheetTab )`
- [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L373) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_MAIN )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L375) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L375) **call_expression** `GetSafeHwnd()`

### CPageCondition::OnBnClickedButtonClose — [L379–383](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L379-L383)

`void CPageCondition::OnBnClickedButtonClose()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L381](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L381) **if_statement** `if ( m_pSheetTab )`
- [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L382) **call_expression** `m_pSheetTab->PageActive( LEVELEDIT_PAGE_MAIN )`

### CPageCondition::OnBnClickedButtonReset — [L385–394](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L385-L394)

`void CPageCondition::OnBnClickedButtonReset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L387) **if_statement** `if ( !m_pGLLand )`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L387) **return_statement** `return;`
- [L387](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L387) **unary_expression** `!m_pGLLand`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L389) **call_expression** `m_pGLLand->GetLevelRequire()`
- [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L389) **init_declarator** `* pREQ = m_pGLLand->GetLevelRequire()`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L390) **if_statement** `if ( !pREQ )`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L390) **return_statement** `return;`
- [L390](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L390) **unary_expression** `!pREQ`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L392) **assignment_expression** `*pREQ = SLEVEL_REQUIRE()`
- [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L392) **call_expression** `SLEVEL_REQUIRE()`
- [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L393) **call_expression** `DataShow()`

### CPageCondition::OnBnClickedButtonReqActP — [L396–399](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L396-L399)

`void CPageCondition::OnBnClickedButtonReqActP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CPageCondition::OnBnClickedButtonReqConP — [L401–404](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L401-L404)

`void CPageCondition::OnBnClickedButtonReqConP()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L22) **call_expression** `IMPLEMENT_DYNAMIC(CPageCondition, CPropertyPage)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L45) **call_expression** `BEGIN_MESSAGE_MAP(CPageCondition, CPropertyPage)`
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L46) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQLEVEL, OnBnClickedButtonReqlevel)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L47) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQITEM, OnBnClickedButtonReqitem)`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L48) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQSKILL, OnBnClickedButtonReqskill)`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L49) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQCOMQUEST, OnBnClickedButtonReqcomquest)`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L50) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQACTQUEST, OnBnClickedButtonReqactquest)`
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L51) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQLIFE, OnBnClickedButtonReqlife)`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L52) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQBRIGHT, OnBnClickedButtonReqbright)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L53) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQITEM_MID, OnEnChangeEditReqitemMid)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L54) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQITEM_SID, OnEnChangeEditReqitemSid)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L55) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQSKILL_MID, OnEnChangeEditReqskillMid)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L56) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQSKILL_SID, OnEnChangeEditReqskillSid)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L57) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQCOMQUESTID, OnEnChangeEditReqcomquestid)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L58) **call_expression** `ON_EN_CHANGE(IDC_EDIT_REQACTQUESTID, OnEnChangeEditReqactquestid)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQITEM_REMOVE, OnBnClickedButtonReqitemRemove)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQSKILL_REMOVE, OnBnClickedButtonReqskillRemove)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQCOMQUEST_REMOVE, OnBnClickedButtonReqcomquestRemove)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQACTQUEST_REMOVE, OnBnClickedButtonReqactquestRemove)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L63) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SAVE, OnBnClickedButtonSave)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_CLOSE, OnBnClickedButtonClose)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_RESET, OnBnClickedButtonReset)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQ_ACT_P, OnBnClickedButtonReqActP)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_REQ_CON_P, OnBnClickedButtonReqConP)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L68) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L45)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L75)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L31)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L370](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L370)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L92), [L393](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L393)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L41)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L253](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L253), [L267](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L267), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L281), [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L294)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L68)
- [`Find`](../../symbols/df.md#sym-df251b06eefdaa932e97b54fbe9a74d3e606fa61): [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L165), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L175), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L239), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L283), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L296)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L155), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L227), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L269)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L145), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L155), [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L165), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L175), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L214), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L227), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L239), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L255), [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L269), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L283), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L296)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L145), [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L214), [L255](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L255)
- [`GetLevelRequire`](../../symbols/19.md#sym-1910b1645de055c27f1e7993a8b75fcf2354cdef): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L104), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L133), [L389](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L389)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L216), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L229)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L148), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L158), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L168), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L178), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L375)
- [`GetTITLE`](../../symbols/dd.md#sym-dde8364981b4cf7e2611d1b6b6dd5f9612168567): [L241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L241)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L190)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L185), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L193), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L194)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L136), [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L137), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L138), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L139), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L141), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L187), [L188](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L188), [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L189), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L195), [L196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L196), [L210](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L210), [L211](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L211), [L223](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L223), [L224](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L224), [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L236)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L22)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L148), [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L158), [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L168), [L178](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L178), [L375](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L375)
- [`NATIVEID_NULL`](../../symbols/ea.md#sym-eababcd4a58f097525119429e3b9eae2b4c8b060): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L163), [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L173)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L46), [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L49), [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L50), [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L51), [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L52), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L67)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L58)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L74)
- [`PageActive`](../../symbols/c0.md#sym-c03bfe9147b42d1c5795c46a46399aea70c30bcb): [L373](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L373), [L382](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L382)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L36)
- [`SLEVEL_REQUIRE`](../../symbols/8e.md#sym-8e713a508aacf01f1537df9d516f62f6f7ca0afc): [L392](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L392)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L120)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L78), [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L79), [L80](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L80), [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L83), [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L84)
- [`SetWin_Combo_Sel`](../../symbols/15.md#sym-15314add2f0ee5869c108e25673bbbe3fdefb677): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L108), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L109), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L123), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L124)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L112), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L113), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L114), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L115), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L117), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L119), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L125), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L126), [L258](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L258), [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L259), [L272](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L272), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L273), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L286), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L299), [L345](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L345), [L346](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L346), [L352](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L352), [L353](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L353), [L359](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L359), [L365](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L365)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L218), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L231), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L243)
- [`ShowItemName`](../../symbols/5b.md#sym-5bc1db7c40a61bf406efc16da9a8b84425fd5af6): [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L314), [L319](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L319)
- [`ShowQuestName`](../../symbols/2f.md#sym-2f0f66a81b55eca4e9f975e91a2e83f7c9d1e774): [L334](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L334), [L339](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L339)
- [`ShowSkillName`](../../symbols/fc.md#sym-fcbf14997a5995267910e238c4514a2f05ffbcb6): [L324](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L324), [L329](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L329)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L107), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L108), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L109), [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L123), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L124), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L218), [L231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L231), [L243](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L243)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L183), [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L185), [L193](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L193), [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L194)

## Lexical fallback (review macro or parser coverage)
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L39) `void CPageCondition::DoDataExchange(CDataExchange* pDX)`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L89) `void CPageCondition::DataSet( GLLandMan* pLand )`
- [L374](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorLevel/PageCondition.cpp#L374) `}else{`
