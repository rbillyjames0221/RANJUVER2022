# RanSource/EditorMobNpc/PageEdit2.cpp

Source: [RanSource/EditorMobNpc/PageEdit2.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp)

- Encoding: `utf-8-sig`; lines: 327
- Parsed function definitions: 23; syntax errors: 0
- Project membership: [RanSource/EditorMobNpc/EditorMobNpc.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpc.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L1) `stdafx.h` — relative-exact: [RanSource/EditorMobNpc/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L5) `EditorMobNpc.h` — relative-exact: [RanSource/EditorMobNpc/EditorMobNpc.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/EditorMobNpc.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L6) `PageEdit2.h` — relative-exact: [RanSource/EditorMobNpc/PageEdit2.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L7) `SheetWithTab.h` — relative-exact: [RanSource/EditorMobNpc/SheetWithTab.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/SheetWithTab.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L10) `DlgSkill.h` — relative-exact: [RanSource/EditorMobNpc/DlgSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/DlgSkill.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L11) `DxEffSinglePropGMan.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Single/DxEffSinglePropGMan.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L12) `DxEffCharData.h` — basename-candidate: [RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/DxEffect/Char/DxEffCharData.h)

## Function list
- [L19–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L19-L35) `CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL ), m_pDataDummy( NULL ), m_nAttack( 0 )` → [`CPageEdit2`](../../symbols/5c.md#sym-5c7b7cee194e430e4e87f80109580b11c012e595)
- [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L37-L42) `CPageEdit2::~CPageEdit2()` → [`~CPageEdit2`](../../symbols/a2.md#sym-a2a156a70f326cca3b430a7cb481a37e7850e926)
- [L44–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L44-L50) `void CPageEdit2::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L75–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L75-L107) `BOOL CPageEdit2::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L109-L122) `BOOL CPageEdit2::CrowSet ( PCROWDATA pCROW )` → [`CrowSet`](../../symbols/7b.md#sym-7bd4ee3c62e27377cee08b51f48e21c13d2f409b)
- [L124–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L124-L127) `void CPageEdit2::CrowClear()` → [`CrowClear`](../../symbols/74.md#sym-74cc2b35b2e367275ddd15f915064e952e3f2c00)
- [L129–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L129-L139) `void CPageEdit2::OnBnClickedButtonPageBack()` → [`OnBnClickedButtonPageBack`](../../symbols/16.md#sym-16a2e40a7eed25c16fdb4aebf18f6a8738dec91d)
- [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L141-L146) `void CPageEdit2::OnBnClickedButtonPageCancel()` → [`OnBnClickedButtonPageCancel`](../../symbols/cc.md#sym-cce765c62709b09a5beaf2f0603d7a9f99505339)
- [L148–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L148-L158) `void CPageEdit2::OnBnClickedButtonPageSave()` → [`OnBnClickedButtonPageSave`](../../symbols/33.md#sym-336f5952aa1acaed56d78a1ccc69914bfaec5d70)
- [L160–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L160-L167) `void CPageEdit2::OnBnClickedButtonAttackMinus()` → [`OnBnClickedButtonAttackMinus`](../../symbols/5c.md#sym-5c4fd9d13520049f0d87b0ef82baf80108bb07ac)
- [L169–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L169-L176) `void CPageEdit2::OnBnClickedButtonAttackAdd()` → [`OnBnClickedButtonAttackAdd`](../../symbols/55.md#sym-554094fb0658585ccdd80d240d23713a06cd6e9d)
- [L178–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L178-L196) `void CPageEdit2::InitBlow()` → [`InitBlow`](../../symbols/0a.md#sym-0a69dd1e33ebcfe7951711731c24d7f28cfe8e67)
- [L198–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L198-L204) `void CPageEdit2::InitSkill()` → [`InitSkill`](../../symbols/13.md#sym-1313afbb809f3ddd9130ca887be2fc13f2da2b22)
- [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L206-L209) `void CPageEdit2::OnCbnSelchangeComboBlowType()` → [`OnCbnSelchangeComboBlowType`](../../symbols/bc.md#sym-bc6854bdb515e8912f8fbdbb14ab984c0439c0a8)
- [L211–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L211-L221) `void CPageEdit2::OnBnClickedButtonAttackSkill()` → [`OnBnClickedButtonAttackSkill`](../../symbols/a2.md#sym-a2109ba8607682cbeaa9e1c750740234490e070e)
- [L223–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L223-L231) `void CPageEdit2::OnBnClickedButtonSelfbody()` → [`OnBnClickedButtonSelfbody`](../../symbols/36.md#sym-36e680aa02ec5ecaaadccc1862aaf312d4b0f69c)
- [L233–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L233-L241) `void CPageEdit2::OnBnClickedButtonTargetbody()` → [`OnBnClickedButtonTargetbody`](../../symbols/5d.md#sym-5d01b6c1f7f0ccf15500f05698e9cb1c129d2f8e)
- [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L243-L250) `void CPageEdit2::OnBnClickedButtonTarget()` → [`OnBnClickedButtonTarget`](../../symbols/68.md#sym-68a32e317d25c20d424249e0f4300b282aa34bf9)
- [L252–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L252-L275) `void CPageEdit2::InitAniList()` → [`InitAniList`](../../symbols/13.md#sym-136659906a93b283633888a232af5aa9d2baa93c)
- [L277–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L277-L300) `void CPageEdit2::InitAniInfo( )` → [`InitAniInfo`](../../symbols/f3.md#sym-f3b898e7d9e9039a11226b2b9737920fe32fca79)
- [L302–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L302-L317) `void CPageEdit2::OnBnClickedButtonUseAni()` → [`OnBnClickedButtonUseAni`](../../symbols/85.md#sym-85c91eb7a53ce7de198c3779b8dea6391f6e7d22)
- [L319–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L319-L322) `void CPageEdit2::OnEnChangeEditAttackSkillMid()` → [`OnEnChangeEditAttackSkillMid`](../../symbols/d1.md#sym-d1ed4df9c9bb9ef4ade7d677d2c71a925cd2b681)
- [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L324-L327) `void CPageEdit2::OnEnChangeEditAttackSkillSid()` → [`OnEnChangeEditAttackSkillSid`](../../symbols/a0.md#sym-a0db2787f5495ee8dff677666d8b820620f85a26)

### CPageEdit2::CPageEdit2 — [L19–35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L19-L35)

`CPageEdit2::CPageEdit2(LOGFONT logfont) : CPropertyPage(CPageEdit2::IDD), m_pFont ( NULL ), m_pDataDummy( NULL ), m_nAttack( 0 )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L25) **assignment_expression** `m_bDlgInit = FALSE`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L26) **assignment_expression** `m_pFont = new CFont()`
- [L26](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L26) **new_expression** `new CFont()`
- [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L27) **call_expression** `m_pFont->CreateFontIndirect(&logfont)`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L29) **assignment_expression** `m_pCrow = NULL`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L30) **assignment_expression** `m_pDummyCrow = new SCROWDATA`
- [L30](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L30) **new_expression** `new SCROWDATA`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L32) **assignment_expression** `m_pDataDummy = new DxSkinDataDummy`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L32) **new_expression** `new DxSkinDataDummy`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L34) **assignment_expression** `sAniAttack = SANIATTACK()`
- [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L34) **call_expression** `SANIATTACK()`

### CPageEdit2::~CPageEdit2 — [L37–42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L37-L42)

`CPageEdit2::~CPageEdit2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L39) **call_expression** `SAFE_DELETE ( m_pFont )`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L40) **call_expression** `SAFE_DELETE ( m_pDummyCrow )`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L41) **call_expression** `SAFE_DELETE ( m_pDataDummy )`

### CPageEdit2::DoDataExchange — [L44–50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L44-L50)

`void CPageEdit2::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L46) **call_expression** `CPropertyPage::DoDataExchange(pDX)`
- [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L47) **call_expression** `DDX_Control(pDX, IDC_LIST_PATTERN, m_listPattern )`
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L48) **call_expression** `DDX_Control(pDX, IDC_LIST_ANI_DIV, m_listDIV )`
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L49) **call_expression** `DDX_Control(pDX, IDC_LIST_ANIM, m_listANI )`

### CPageEdit2::OnInitDialog — [L75–107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L75-L107)

`BOOL CPageEdit2::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L77) **call_expression** `CPropertyPage::OnInitDialog()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L78) **call_expression** `m_pSheetTab->ChangeDialogFont( this, m_pFont, CDF_TOPLEFT )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L79) **assignment_expression** `m_bDlgInit = TRUE`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85) **binary_expression** `m_listPattern.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85) **binary_expression** `m_listPattern.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85) **call_expression** `m_listPattern.GetExtendedStyle()`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85) **call_expression** `m_listPattern.SetExtendedStyle ( m_listPattern.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L86) **call_expression** `m_listPattern.GetClientRect ( &rectCtrl )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L87) **assignment_expression** `lnWidth = rectCtrl.right - rectCtrl.left`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L87) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L89) **init_declarator** `nColumnCount = 4`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L90) **init_declarator** `* szColumnName1[nColumnCount] = { "<string>", "<string>", "<string>", "<string>" }`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L91) **init_declarator** `nColumnWidthPercent1[nColumnCount] = { 11, 58, 16, 15 }`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L93) **binary_expression** `i < nColumnCount`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L93) **for_statement** `for ( int i = 0; i < nColumnCount; i++ )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L93) **init_declarator** `i = 0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L93) **update_expression** `i++`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L95) **assignment_expression** `lvColumn.mask = LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L95) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L95) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L95) **binary_expression** `LVCF_FMT \| LVCF_SUBITEM \| LVCF_TEXT \| LVCF_WIDTH`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L96) **assignment_expression** `lvColumn.fmt = LVCFMT_LEFT`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L97) **assignment_expression** `lvColumn.pszText = szColumnName1[i]`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L98) **assignment_expression** `lvColumn.iSubItem = i`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L99) **assignment_expression** `lvColumn.cx = ( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L99) **binary_expression** `( lnWidth*nColumnWidthPercent1[i] ) / 100`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L99) **binary_expression** `lnWidth*nColumnWidthPercent1[i]`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L100) **call_expression** `m_listPattern.InsertColumn (i, &lvColumn )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L103) **call_expression** `DataDefault()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L104) **call_expression** `DataShow()`
- [L106](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L106) **return_statement** `return TRUE;`

### CPageEdit2::CrowSet — [L109–122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L109-L122)

`BOOL CPageEdit2::CrowSet ( PCROWDATA pCROW )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L111) **if_statement** `if ( m_pCrow )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L111) **return_statement** `return FALSE;`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L112) **assignment_expression** `m_pCrow = pCROW`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L113) **call_expression** `m_pDummyCrow->Assign( *m_pCrow )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L115) **if_statement** `if ( m_bDlgInit )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L117) **call_expression** `DataDefault()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L118) **call_expression** `DataShow()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L121) **return_statement** `return TRUE;`

### CPageEdit2::CrowClear — [L124–127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L124-L127)

`void CPageEdit2::CrowClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L126) **assignment_expression** `m_pCrow = NULL`

### CPageEdit2::OnBnClickedButtonPageBack — [L129–139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L129-L139)

`void CPageEdit2::OnBnClickedButtonPageBack()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L131) **call_expression** `DataSave()`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L131) **if_statement** `if ( !DataSave() )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L131) **return_statement** `return;`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L131) **unary_expression** `!DataSave()`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L134) **call_expression** `sCROW.Assign( *m_pDummyCrow )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L135) **call_expression** `GLCrowDataMan::GetInstance()`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L135) **call_expression** `GLCrowDataMan::GetInstance().InsertCrowData ( m_pDummyCrow->m_sBasic.sNativeID, &sCROW )`
- [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L137) **call_expression** `m_pSheetTab->ActivePageEdit1( m_CallPage, m_pCrow )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L138) **assignment_expression** `m_pCrow = NULL`

### CPageEdit2::OnBnClickedButtonPageCancel — [L141–146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L141-L146)

`void CPageEdit2::OnBnClickedButtonPageCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L143) **assignment_expression** `m_pCrow = NULL`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L144) **if_statement** `if ( m_pSheetTab )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L145) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit2::OnBnClickedButtonPageSave — [L148–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L148-L158)

`void CPageEdit2::OnBnClickedButtonPageSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L150) **call_expression** `DataSave()`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L150) **if_statement** `if ( !DataSave() )`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L150) **return_statement** `return;`
- [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L150) **unary_expression** `!DataSave()`
- [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L153) **call_expression** `sCROW.Assign( *m_pDummyCrow )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L154) **call_expression** `GLCrowDataMan::GetInstance()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L154) **call_expression** `GLCrowDataMan::GetInstance().InsertCrowData ( m_pDummyCrow->m_sBasic.sNativeID, &sCROW )`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L156) **assignment_expression** `m_pCrow = NULL`
- [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L157) **call_expression** `m_pSheetTab->ActivePageTree( FALSE )`

### CPageEdit2::OnBnClickedButtonAttackMinus — [L160–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L160-L167)

`void CPageEdit2::OnBnClickedButtonAttackMinus()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L162) **call_expression** `AttackSave( m_nAttack )`
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L163) **update_expression** `m_nAttack --`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L164) **binary_expression** `m_nAttack <= 0`
- [L164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L164) **if_statement** `if ( m_nAttack <= 0 )`
- [L165](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L165) **assignment_expression** `m_nAttack = 0`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L166) **call_expression** `AttackShow( m_nAttack )`

### CPageEdit2::OnBnClickedButtonAttackAdd — [L169–176](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L169-L176)

`void CPageEdit2::OnBnClickedButtonAttackAdd()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L171) **call_expression** `AttackSave( m_nAttack )`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L172) **update_expression** `m_nAttack ++`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L173) **binary_expression** `m_nAttack >= SCROWDATA::EMMAXATTACK`
- [L173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L173) **if_statement** `if ( m_nAttack >= SCROWDATA::EMMAXATTACK )`
- [L174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L174) **update_expression** `m_nAttack --`
- [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L175) **call_expression** `AttackShow( m_nAttack )`

### CPageEdit2::InitBlow — [L178–196](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L178-L196)

`void CPageEdit2::InitBlow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L180) **call_expression** `GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE )`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L180) **call_expression** `static_cast<EMSTATE_BLOW> ( GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE ))`
- [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L180) **init_declarator** `emTYPE = static_cast<EMSTATE_BLOW> ( GetWin_Combo_Sel( this, IDC_COMBO_BLOW_TYPE ))`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L182) **binary_expression** `emTYPE!=EMBLOW_NONE`
- [L182](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L182) **init_declarator** `bSTATE_BLOW = ( emTYPE!=EMBLOW_NONE )`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L183) **init_declarator** `bBLOW_VAR1(TRUE)`
- [L183](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L183) **init_declarator** `bBLOW_VAR2(TRUE)`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L184) **call_expression** `COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L184) **init_declarator** `*szBLOW_VAR1 = COMMENT::BLOW_VAR1[emTYPE].c_str()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L185) **call_expression** `COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L185) **init_declarator** `*szBLOW_VAR2 = COMMENT::BLOW_VAR2[emTYPE].c_str()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186) **assignment_expression** `bBLOW_VAR1 = FALSE`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186) **call_expression** `COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186) **call_expression** `strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186) **if_statement** `if ( !strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str()) )`
- [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186) **unary_expression** `!strcmp(szBLOW_VAR1, COMMENT::BLOW_VAR1[EMBLOW_NONE].c_str())`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187) **assignment_expression** `bBLOW_VAR2 = FALSE`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187) **call_expression** `COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187) **call_expression** `strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187) **if_statement** `if ( !strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str()) )`
- [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187) **unary_expression** `!strcmp(szBLOW_VAR2, COMMENT::BLOW_VAR2[EMBLOW_NONE].c_str())`
- [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L189) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_TIME, bSTATE_BLOW )`
- [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L190) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_CHANCE, bSTATE_BLOW )`
- [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L191) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR1, bBLOW_VAR1 )`
- [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L192) **call_expression** `SetWin_Enable ( this, IDC_EDIT_BLOW_VAR2, bBLOW_VAR2 )`
- [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L194) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_OPTION1, szBLOW_VAR1 )`
- [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L195) **call_expression** `SetWin_Text ( this, IDC_STATIC_BLOW_OPTION2, szBLOW_VAR2 )`

### CPageEdit2::InitSkill — [L198–204](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L198-L204)

`void CPageEdit2::InitSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L200) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_MID )`
- [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L200) **init_declarator** `wMID = GetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_MID )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L201) **call_expression** `GetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_SID )`
- [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L201) **init_declarator** `wSID = GetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_SID )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L202) **call_expression** `GLSkillMan::GetInstance()`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L202) **call_expression** `GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L202) **init_declarator** `pSKILL = GLSkillMan::GetInstance().GetData( wMID, wSID )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L203) **call_expression** `SetWin_Text( this, IDC_EDIT_ATTACK_SKILL_NAME, pSKILL? pSKILL->GetName() : "<string>" )`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L203) **call_expression** `pSKILL->GetName()`
- [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L203) **conditional_expression** `pSKILL? pSKILL->GetName() : "<string>"`

### CPageEdit2::OnCbnSelchangeComboBlowType — [L206–209](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L206-L209)

`void CPageEdit2::OnCbnSelchangeComboBlowType()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L208) **call_expression** `InitBlow()`

### CPageEdit2::OnBnClickedButtonAttackSkill — [L211–221](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L211-L221)

`void CPageEdit2::OnBnClickedButtonAttackSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L214) **binary_expression** `dlg.DoModal() == IDOK`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L214) **call_expression** `dlg.DoModal()`
- [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L214) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L216](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L216) **init_declarator** `sID = dlg.m_SELECTED`
- [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L217) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_MID, sID.wMainID )`
- [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L218) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ATTACK_SKILL_SID, sID.wSubID )`
- [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L219) **call_expression** `InitSkill()`

### CPageEdit2::OnBnClickedButtonSelfbody — [L223–231](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L223-L231)

`void CPageEdit2::OnBnClickedButtonSelfbody()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L225](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L225) **init_declarator** `szFilter = "<string>"`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L226) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L226](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L226) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L227) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L227) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L227) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L229) **binary_expression** `dlg.DoModal() == IDOK`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L229) **call_expression** `dlg.DoModal()`
- [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L229) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230) **call_expression** `SetWin_Text ( this, IDC_EDIT_ATTACK_SELFBODY, dlg.GetFileName().GetString() )`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230) **call_expression** `dlg.GetFileName()`
- [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit2::OnBnClickedButtonTargetbody — [L233–241](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L233-L241)

`void CPageEdit2::OnBnClickedButtonTargetbody()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L235](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L235) **init_declarator** `szFilter = "<string>"`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L236) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L236](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L236) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L237) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffcharDataMan::GetInstance().GetPath ()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L237) **call_expression** `DxEffcharDataMan::GetInstance()`
- [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L237) **call_expression** `DxEffcharDataMan::GetInstance().GetPath ()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L239) **binary_expression** `dlg.DoModal() == IDOK`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L239) **call_expression** `dlg.DoModal()`
- [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L239) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240) **call_expression** `SetWin_Text ( this, IDC_EDIT_ATTACK_TARGETBODY, dlg.GetFileName().GetString() )`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240) **call_expression** `dlg.GetFileName()`
- [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit2::OnBnClickedButtonTarget — [L243–250](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L243-L250)

`void CPageEdit2::OnBnClickedButtonTarget()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L245](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L245) **init_declarator** `szFilter = "<string>"`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L246) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L246](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L246) **init_declarator** `dlg(TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this)`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L247) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L247) **call_expression** `DxEffSinglePropGMan::GetInstance()`
- [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L247) **call_expression** `DxEffSinglePropGMan::GetInstance().GetPath ()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L248) **binary_expression** `dlg.DoModal() == IDOK`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L248) **call_expression** `dlg.DoModal()`
- [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L248) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249) **call_expression** `SetWin_Text ( this, IDC_EDIT_ATTACK_TARGET, dlg.GetFileName().GetString() )`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249) **call_expression** `dlg.GetFileName()`
- [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249) **call_expression** `dlg.GetFileName().GetString()`

### CPageEdit2::InitAniList — [L252–275](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L252-L275)

`void CPageEdit2::InitAniList()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L254) **call_expression** `m_listANI.ResetContent()`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L256) **if_statement** `if( !m_pDummyCrow )`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L256) **return_statement** `return;`
- [L256](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L256) **unary_expression** `!m_pDummyCrow`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L257) **if_statement** `if( !m_pDataDummy )`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L257) **return_statement** `return;`
- [L257](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L257) **unary_expression** `!m_pDataDummy`
- [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L259) **call_expression** `m_pDataDummy->CleanUp()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L261) **call_expression** `m_pDataDummy->LoadFile ( m_pDummyCrow->GetSkinObjFile() )`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L261) **call_expression** `m_pDummyCrow->GetSkinObjFile()`
- [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L261) **init_declarator** `bOK = m_pDataDummy->LoadFile ( m_pDummyCrow->GetSkinObjFile() )`
- [L262](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L262) **if_statement** `if ( bOK )`
- [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L264) **call_expression** `m_listANI.SetRedraw( FALSE )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266) **binary_expression** `i < m_pDataDummy->m_vecANIMINFO.size()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266) **call_expression** `m_pDataDummy->m_vecANIMINFO.size()`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266) **for_statement** `for( size_t i=0; i < m_pDataDummy->m_vecANIMINFO.size(); ++i )`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266) **init_declarator** `i=0`
- [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266) **update_expression** `++i`
- [L268](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L268) **init_declarator** `* pINFO = m_pDataDummy->m_vecANIMINFO[i]`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L269) **call_expression** `m_listANI.AddString( pINFO->m_szName )`
- [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L269) **init_declarator** `nInsert = m_listANI.AddString( pINFO->m_szName )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L270) **call_expression** `m_listANI.SetItemData( nInsert, (DWORD_PTR)pINFO )`
- [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L270) **cast_expression** `(DWORD_PTR)pINFO`
- [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L273) **call_expression** `m_listANI.SetRedraw( TRUE )`

### CPageEdit2::InitAniInfo — [L277–300](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L277-L300)

`void CPageEdit2::InitAniInfo( )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L280) **call_expression** `COMMENT::ANI_MAINTYPE_CHAR[sAniAttack.m_MainType].c_str()`
- [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L280) **call_expression** `SetWin_Text( this, IDC_EDIT_ANI_MAIN, COMMENT::ANI_MAINTYPE_CHAR[sAniAttack.m_MainType].c_str() )`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L281) **call_expression** `COMMENT::ANI_SUBTYPE_SKILL[sAniAttack.m_SubType].c_str()`
- [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L281) **call_expression** `SetWin_Text( this, IDC_EDIT_ANI_SUB, COMMENT::ANI_SUBTYPE_SKILL[sAniAttack.m_SubType].c_str() )`
- [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L282) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_TIME_START, sAniAttack.m_dwSTime )`
- [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L283) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_TIME_END, sAniAttack.m_dwETime )`
- [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L284) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_TIME_UNIT, sAniAttack.m_UNITTIME )`
- [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L285) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_FLAGS, sAniAttack.m_dwFlags )`
- [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L286) **call_expression** `SetWin_Num_int( this, IDC_EDIT_ANI_DIV, sAniAttack.m_wDivCount )`
- [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L288) **call_expression** `m_listDIV.ResetContent()`
- [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L289) **call_expression** `m_listDIV.SetRedraw( FALSE )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L291) **binary_expression** `i < sAniAttack.m_wDivCount`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L291) **for_statement** `for( int i=0; i < sAniAttack.m_wDivCount; ++i )`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L291) **init_declarator** `i=0`
- [L291](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L291) **update_expression** `++i`
- [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L294) **call_expression** `strDIV.Format( "<string>", sAniAttack.m_wDivFrame[i] )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L295) **call_expression** `m_listDIV.AddString( strDIV.GetString() )`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L295) **call_expression** `strDIV.GetString()`
- [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L295) **init_declarator** `nINSERT = m_listDIV.AddString( strDIV.GetString() )`
- [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L296) **call_expression** `m_listDIV.SetItemData( nINSERT, sAniAttack.m_wDivFrame[i] )`
- [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L299) **call_expression** `m_listDIV.SetRedraw( TRUE )`

### CPageEdit2::OnBnClickedButtonUseAni — [L302–317](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L302-L317)

`void CPageEdit2::OnBnClickedButtonUseAni()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L304) **if_statement** `if( !m_pDummyCrow )`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L304) **return_statement** `return;`
- [L304](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L304) **unary_expression** `!m_pDummyCrow`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L305) **if_statement** `if( !m_pDataDummy )`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L305) **return_statement** `return;`
- [L305](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L305) **unary_expression** `!m_pDataDummy`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L307) **call_expression** `m_listANI.GetCurSel()`
- [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L307) **init_declarator** `nIndex = m_listANI.GetCurSel()`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L308) **binary_expression** `nIndex==LB_ERR`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L308) **if_statement** `if ( nIndex==LB_ERR )`
- [L308](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L308) **return_statement** `return;`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L310) **call_expression** `m_listANI.GetItemData ( nIndex )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L310) **cast_expression** `(SANIMCONINFO*)m_listANI.GetItemData ( nIndex )`
- [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L310) **init_declarator** `* pINFO = (SANIMCONINFO*)m_listANI.GetItemData ( nIndex )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L311) **if_statement** `if ( !pINFO )`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L311) **return_statement** `return;`
- [L311](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L311) **unary_expression** `!pINFO`
- [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L313) **call_expression** `SetWin_Text( this, IDC_EDIT_ANI_NAME, pINFO->m_szName )`
- [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L314) **call_expression** `sAniAttack.Assign( pINFO )`
- [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L316) **call_expression** `InitAniInfo()`

### CPageEdit2::OnEnChangeEditAttackSkillMid — [L319–322](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L319-L322)

`void CPageEdit2::OnEnChangeEditAttackSkillMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L321) **call_expression** `InitSkill()`

### CPageEdit2::OnEnChangeEditAttackSkillSid — [L324–327](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L324-L327)

`void CPageEdit2::OnEnChangeEditAttackSkillSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L326) **call_expression** `InitSkill()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CPageEdit2, CPropertyPage)`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L53) **call_expression** `BEGIN_MESSAGE_MAP(CPageEdit2, CPropertyPage)`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L54) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_BACK, OnBnClickedButtonPageBack)`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L55) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_CANCEL, OnBnClickedButtonPageCancel)`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L56) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PAGE_SAVE, OnBnClickedButtonPageSave)`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L57) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ATTACK_MINUS, OnBnClickedButtonAttackMinus)`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L58) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ATTACK_ADD, OnBnClickedButtonAttackAdd)`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L59) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PATTERN_ADD, OnBnClickedButtonPatternAdd)`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L60) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PATTERN_EDIT, OnBnClickedButtonPatternEdit)`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L61) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PATTERN_DELETE, OnBnClickedButtonPatternDelete)`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L62) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_PATTERN_SAVE, OnBnClickedButtonPatternSave)`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L63) **call_expression** `ON_CBN_SELCHANGE(IDC_COMBO_BLOW_TYPE, OnCbnSelchangeComboBlowType)`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L64) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_ATTACK_SKILL, OnBnClickedButtonAttackSkill)`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L65) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_SELFBODY, OnBnClickedButtonSelfbody)`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L66) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TARGETBODY, OnBnClickedButtonTargetbody)`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L67) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_TARGET, OnBnClickedButtonTarget)`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L68) **call_expression** `ON_BN_CLICKED(IDC_BUTTON_USE_ANI, OnBnClickedButtonUseAni)`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L69) **call_expression** `ON_EN_CHANGE(IDC_EDIT_ATTACK_SKILL_MID, OnEnChangeEditAttackSkillMid)`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L70) **call_expression** `ON_EN_CHANGE(IDC_EDIT_ATTACK_SKILL_SID, OnEnChangeEditAttackSkillSid)`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L71) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`ActivePageEdit1`](../../symbols/c0.md#sym-c03f0b242fdc594f79d309da2e1521641d0adf30): [L137](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L137)
- [`ActivePageTree`](../../symbols/b0.md#sym-b0ba7e07cc4f82729e01cb314910576d807c73f1): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L145), [L157](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L157)
- [`AddString`](../../symbols/af.md#sym-af49a03c2b7065f85bbb5ebbb24d094c86351f23): [L269](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L269), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L295)
- [`Assign`](../../symbols/24.md#sym-2444928438f54ef4414cddff39193096c12629aa): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L113), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L134), [L153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L153), [L314](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L314)
- [`AttackSave`](../../symbols/fe.md#sym-fe22362ffa170fd54308ce884e48c8364c38f230): [L162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L162), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L171)
- [`AttackShow`](../../symbols/a7.md#sym-a76cdd296f4997dc0d3197caccd3923168544408): [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L166), [L175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L175)
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L53)
- [`ChangeDialogFont`](../../symbols/00.md#sym-00686c9421a0027aae9e5d14f7809cf0a9135046): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L78)
- [`CleanUp`](../../symbols/c9.md#sym-c9388b9aa41a9bd92c263b896929b8c40494f059): [L259](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L259)
- [`CreateFontIndirect`](../../symbols/f9.md#sym-f9d98bf4e45b298ccf5af30f68937aa47c35285c): [L27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L27)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L47](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L47), [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L48), [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L49)
- [`DataDefault`](../../symbols/34.md#sym-342615c99048fc966e24ba300ee92a2c18f43501): [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L103), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L117)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L131), [L150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L150)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L104), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L118)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L46](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L46)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L214](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L214), [L229](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L229), [L239](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L239), [L248](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L248)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L71)
- [`Format`](../../symbols/04.md#sym-041a5dec481d6bf0724caeaa84bc135d7d9062d4): [L294](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L294)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L86)
- [`GetCurSel`](../../symbols/85.md#sym-850fd480ab244bf2c02a3ab7e15c7d9db61e87d3): [L307](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L307)
- [`GetData`](../../symbols/26.md#sym-26c56148f78de270a5cb919b104b55f901c44db3): [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L202)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L135), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L154), [L202](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L202), [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L227), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L237), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L247)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L310](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L310)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L203)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L227](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L227), [L237](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L237), [L247](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L247)
- [`GetSkinObjFile`](../../symbols/7b.md#sym-7b1a901b87742ee580ad7317f888369f01388601): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L261)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249), [L295](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L295)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L180)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L200](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L200), [L201](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L201)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L17)
- [`InitAniInfo`](../../symbols/f3.md#sym-f3b898e7d9e9039a11226b2b9737920fe32fca79): [L316](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L316)
- [`InitBlow`](../../symbols/0a.md#sym-0a69dd1e33ebcfe7951711731c24d7f28cfe8e67): [L208](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L208)
- [`InitSkill`](../../symbols/13.md#sym-1313afbb809f3ddd9130ca887be2fc13f2da2b22): [L219](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L219), [L321](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L321), [L326](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L326)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L100)
- [`InsertCrowData`](../../symbols/9d.md#sym-9da38234bcf0b7f2793c5d1bfad04e20c8cba81b): [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L135), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L154)
- [`LoadFile`](../../symbols/59.md#sym-59ee7110b16f2ee9279e975045a71b3b2753da6e): [L261](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L261)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L55), [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L56), [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L57), [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L58), [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L61), [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L62), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L65), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L68)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L63)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L69), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L70)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L77](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L77)
- [`ResetContent`](../../symbols/92.md#sym-9235182036c86bc068ec44cfcb96bcd5e8817225): [L254](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L254), [L288](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L288)
- [`SAFE_DELETE`](../../symbols/17.md#sym-172d7cf07770988a55106fa63c1ae16fbd0878c4): [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L41)
- [`SANIATTACK`](../../symbols/0f.md#sym-0f2b63686c01e14b3f9cdfd9f65e2d0048199788): [L34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L34)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L85)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L270](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L270), [L296](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L296)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L264](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L264), [L273](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L273), [L289](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L289), [L299](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L299)
- [`SetWin_Enable`](../../symbols/c3.md#sym-c3f612b88cc05254fa28f89d7417287e8ef1f2e7): [L189](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L189), [L190](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L190), [L191](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L191), [L192](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L192)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L217](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L217), [L218](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L218), [L282](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L282), [L283](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L283), [L284](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L284), [L285](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L285), [L286](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L286)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L194](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L194), [L195](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L195), [L203](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L203), [L230](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L230), [L240](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L240), [L249](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L249), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L280), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L281), [L313](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L313)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L184](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L184), [L185](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L185), [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187), [L280](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L280), [L281](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L281)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L266](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L266)
- [`static_cast`](../../symbols/b0.md#sym-b07a87de0d75e1f3a716ff5035e105216d98e310): [L180](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L180)
- [`strcmp`](../../symbols/32.md#sym-3289abc05c29277963cd4055ebe06c540bfdc397): [L186](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L186), [L187](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L187)

## Lexical fallback (review macro or parser coverage)
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/EditorMobNpc/PageEdit2.cpp#L44) `void CPageEdit2::DoDataExchange(CDataExchange* pDX)`
