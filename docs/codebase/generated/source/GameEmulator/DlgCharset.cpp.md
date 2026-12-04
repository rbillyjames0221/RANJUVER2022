# RanSource/GameEmulator/DlgCharset.cpp

Source: [RanSource/GameEmulator/DlgCharset.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp)

- Encoding: `utf-8-sig`; lines: 171
- Parsed function definitions: 13; syntax errors: 0
- Project membership: [RanSource/GameEmulator/GameEmulator.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GameEmulator/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L5) `GameEmulator.h` — relative-exact: [RanSource/GameEmulator/GameEmulator.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/GameEmulator.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L6) `DlgCharset.h` — relative-exact: [RanSource/GameEmulator/DlgCharset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L7) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L10) `GLCharDefine.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLCharDefine.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLCharDefine.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L11) `s_NetGlobal.h` — basename-candidate: [RanSource/Lib_Network/s_NetGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Network/s_NetGlobal.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L12) `GLogic.h` — basename-candidate: [RanSource/Lib_Engine/G-Logic/GLogic.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Engine/G-Logic/GLogic.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L13) `.\dlgcharset.h` — relative-casefold: [RanSource/GameEmulator/DlgCharset.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.h)

## Function list
- [L20–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L20-L25) `CDlgCharset::CDlgCharset(CWnd* pParent /*=NULL*/) : CDialog(CDlgCharset::IDD, pParent) , sCharacter()` → [`CDlgCharset`](../../symbols/4e.md#sym-4e6be5dd0812fd82ae7ef6bc41c8dd60d8565098)
- [L27–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L27-L29) `CDlgCharset::~CDlgCharset()` → [`~CDlgCharset`](../../symbols/82.md#sym-8240c7519602016f3eadfd479a2c4ba5156b8f1e)
- [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L31-L34) `void CDlgCharset::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L49–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L49-L59) `BOOL CDlgCharset::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L61–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L61-L72) `void CDlgCharset::OnBnClickedBtnCharset()` → [`OnBnClickedBtnCharset`](../../symbols/40.md#sym-4034b9f550f1c0e81d2fd49da014eb553d4d0722)
- [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L74-L79) `void CDlgCharset::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L80–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L80-L109) `void CDlgCharset::OnBnClickedAll()` → [`OnBnClickedAll`](../../symbols/1f.md#sym-1f5691a4b8ab57f887d6ca2cc2a951b2a8d7d653)
- [L110–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L110-L149) `void CDlgCharset::GetSettings()` → [`GetSettings`](../../symbols/ec.md#sym-ec6d56cd0290c33c88dd0b1a72cff0d6b26d434a)
- [L150–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L150-L153) `void CDlgCharset::OnBnClickedChk100kActivity2()` → [`OnBnClickedChk100kActivity2`](../../symbols/db.md#sym-db0ad1334f3ba64b620cc43d60e5768be9487667)
- [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L155-L158) `void CDlgCharset::OnBnClickedChk100kActivity()` → [`OnBnClickedChk100kActivity`](../../symbols/ae.md#sym-ae85cc1cd8df8f8ad785e83120c27b122d9d3042)
- [L159–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L159-L162) `void CDlgCharset::OnBnClickedChk100kSkillPoints()` → [`OnBnClickedChk100kSkillPoints`](../../symbols/55.md#sym-55aff59ac1c45a1ea5fc6678d2b7ba19f1b16f4b)
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L163-L166) `void CDlgCharset::OnCbnSelchangeEditClass()` → [`OnCbnSelchangeEditClass`](../../symbols/48.md#sym-485c351266c021e1c874fa8fe71ef08637943b6d)
- [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L168-L171) `void CDlgCharset::OnBnClickedChkMaxlevel2()` → [`OnBnClickedChkMaxlevel2`](../../symbols/90.md#sym-90d0b39ad3b629e7f236640d27b30da3f1f264f6)

### CDlgCharset::CDlgCharset — [L20–25](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L20-L25)

`CDlgCharset::CDlgCharset(CWnd* pParent /*=NULL*/) : CDialog(CDlgCharset::IDD, pParent) , sCharacter()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::~CDlgCharset — [L27–29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L27-L29)

`CDlgCharset::~CDlgCharset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::DoDataExchange — [L31–34](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L31-L34)

`void CDlgCharset::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L33) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgCharset::OnInitDialog — [L49–59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L49-L59)

`BOOL CDlgCharset::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L51) **call_expression** `CDialog::OnInitDialog()`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L53) **call_expression** `SetWin_Text( this, IDC_EDIT_CHARSET, sCharacter.strCharSet.c_str() )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L53) **call_expression** `sCharacter.strCharSet.c_str()`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L54) **call_expression** `SetWin_Text( this, IDC_EDIT_CHARNAME, sCharacter.strCharName.c_str() )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L54) **call_expression** `sCharacter.strCharName.c_str()`
- [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L56) **call_expression** `CheckRadioButton( IDC_RD_NORMAL, IDC_RD_ADMIN, IDC_RD_NORMAL )`
- [L58](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L58) **return_statement** `return TRUE;`

### CDlgCharset::OnBnClickedBtnCharset — [L61–72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L61-L72)

`void CDlgCharset::OnBnClickedBtnCharset()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L63) **init_declarator** `szFilter = "<string>"`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L64) **binary_expression** `OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L64) **init_declarator** `dlg ( TRUE,"<string>",NULL,OFN_HIDEREADONLY\|OFN_OVERWRITEPROMPT, szFilter, this )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L66) **assignment_expression** `dlg.m_ofn.lpstrInitialDir = GLOGIC::GetPath ()`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L66) **call_expression** `GLOGIC::GetPath ()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L67) **binary_expression** `dlg.DoModal() == IDOK`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L67) **call_expression** `dlg.DoModal()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L67) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L69) **assignment_expression** `sCharacter.strCharSet = dlg.GetFileName().GetString()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L69) **call_expression** `dlg.GetFileName()`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L69) **call_expression** `dlg.GetFileName().GetString()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L70) **call_expression** `SetWin_Text( this, IDC_EDIT_CHARSET, sCharacter.strCharSet.c_str() )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L70) **call_expression** `sCharacter.strCharSet.c_str()`

### CDlgCharset::OnBnClickedOk — [L74–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L74-L79)

`void CDlgCharset::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L76) **call_expression** `GetSettings()`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L78) **call_expression** `CDialog::OnOK()`

### CDlgCharset::OnBnClickedAll — [L80–109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L80-L109)

`void CDlgCharset::OnBnClickedAll()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L82) **call_expression** `GetWin_Check( this, IDC_CHK_ALL )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L82) **init_declarator** `bAll = GetWin_Check( this, IDC_CHK_ALL )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L83) **if_statement** `if ( bAll )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L85) **call_expression** `CheckDlgButton( IDC_RD_ADMIN, TRUE )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L86) **call_expression** `CheckDlgButton( IDC_RD_NORMAL, FALSE )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L87) **call_expression** `SetWin_Check( this, IDC_CHK_MAXLEVEL, TRUE )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L88) **call_expression** `SetWin_Check( this, IDC_CHK_MAXSTATS, TRUE )`
- [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L89) **call_expression** `SetWin_Check( this, IDC_CHK_ALLSKILLS, TRUE )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L90) **call_expression** `SetWin_Check( this, IDC_CHK_100K_CONTRIB, TRUE )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L91) **call_expression** `SetWin_Check( this, IDC_CHK_100K_ACTIVITY, TRUE )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L92) **call_expression** `SetWin_Check( this, IDC_CHK_100K_SKILLPOINTS, TRUE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L93) **call_expression** `SetWin_Check( this, IDC_CHK_1BGOLD, TRUE )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L97) **call_expression** `CheckDlgButton( IDC_RD_NORMAL, TRUE )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L98) **call_expression** `CheckDlgButton( IDC_RD_ADMIN, FALSE )`
- [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L99) **call_expression** `SetWin_Check( this, IDC_CHK_MAXLEVEL, FALSE )`
- [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L100) **call_expression** `SetWin_Check( this, IDC_CHK_MAXSTATS, FALSE )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L101) **call_expression** `SetWin_Check( this, IDC_CHK_ALLSKILLS, FALSE )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L102) **call_expression** `SetWin_Check( this, IDC_CHK_100K_CONTRIB, FALSE )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L103) **call_expression** `SetWin_Check( this, IDC_CHK_100K_ACTIVITY, FALSE )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L104) **call_expression** `SetWin_Check( this, IDC_CHK_100K_SKILLPOINTS, FALSE )`
- [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L105) **call_expression** `SetWin_Check( this, IDC_CHK_1BGOLD, FALSE )`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L108) **call_expression** `GetSettings()`

### CDlgCharset::GetSettings — [L110–149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L110-L149)

`void CDlgCharset::GetSettings()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L112) **assignment_expression** `sCharacter = SCHARSET()`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L112) **call_expression** `SCHARSET()`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L113) **assignment_expression** `sCharacter.nUserLevel = USER_COMMON`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L114) **assignment_expression** `sCharacter.bMaxLevel = GetWin_Check( this, IDC_CHK_MAXLEVEL )`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L114) **call_expression** `GetWin_Check( this, IDC_CHK_MAXLEVEL )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L115) **assignment_expression** `sCharacter.bMaxStats = GetWin_Check( this, IDC_CHK_MAXSTATS )`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L115) **call_expression** `GetWin_Check( this, IDC_CHK_MAXSTATS )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L116) **assignment_expression** `sCharacter.bAllSkills = GetWin_Check( this, IDC_CHK_ALLSKILLS )`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L116) **call_expression** `GetWin_Check( this, IDC_CHK_ALLSKILLS )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L117) **assignment_expression** `sCharacter.b1BGold = GetWin_Check( this, IDC_CHK_1BGOLD )`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L117) **call_expression** `GetWin_Check( this, IDC_CHK_1BGOLD )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L118) **assignment_expression** `sCharacter.b100KContrib = GetWin_Check( this, IDC_CHK_100K_CONTRIB )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L118) **call_expression** `GetWin_Check( this, IDC_CHK_100K_CONTRIB )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L119) **assignment_expression** `sCharacter.b100KActivity = GetWin_Check( this, IDC_CHK_100K_ACTIVITY )`
- [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L119) **call_expression** `GetWin_Check( this, IDC_CHK_100K_ACTIVITY )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L120) **assignment_expression** `sCharacter.b100KSkillPoints = GetWin_Check( this, IDC_CHK_100K_SKILLPOINTS )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L120) **call_expression** `GetWin_Check( this, IDC_CHK_100K_SKILLPOINTS )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L121) **assignment_expression** `sCharacter.bChaGenderM = GetWin_Check(this, IDC_CHK_MALE )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L121) **call_expression** `GetWin_Check(this, IDC_CHK_MALE )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L122) **assignment_expression** `sCharacter.bChaGenderF = GetWin_Check(this, IDC_CHK_FEMALE )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L122) **call_expression** `GetWin_Check(this, IDC_CHK_FEMALE )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L123) **call_expression** `GetWin_Text( this, IDC_EDIT_CLASS )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L123) **init_declarator** `strChaClass = GetWin_Text( this, IDC_EDIT_CLASS )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L125) **call_expression** `strChaClass.size()`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L125) **if_statement** `if( strChaClass.size() )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L127) **assignment_expression** `sCharacter.strChaClass = strChaClass.c_str()`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L127) **call_expression** `strChaClass.c_str()`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L129) **call_expression** `IsDlgButtonChecked( IDC_RD_GM )`
- [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L129) **if_statement** `if ( IsDlgButtonChecked( IDC_RD_GM ))`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L131) **assignment_expression** `sCharacter.nUserLevel = USER_GM3`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L133) **call_expression** `IsDlgButtonChecked( IDC_RD_ADMIN )`
- [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L133) **if_statement** `if ( IsDlgButtonChecked( IDC_RD_ADMIN ))`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L135) **assignment_expression** `sCharacter.nUserLevel = USER_MASTER`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L138) **call_expression** `GetWin_Text( this, IDC_EDIT_CHARNAME )`
- [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L138) **init_declarator** `strCharacterName = GetWin_Text( this, IDC_EDIT_CHARNAME )`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L139) **call_expression** `strCharacterName.size()`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L139) **if_statement** `if ( strCharacterName.size() )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L141) **assignment_expression** `sCharacter.strCharName = strCharacterName.c_str()`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L141) **call_expression** `strCharacterName.c_str()`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L144) **call_expression** `GetWin_Text( this, IDC_EDIT_CHARSET )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L144) **init_declarator** `strCharSetFile = GetWin_Text( this, IDC_EDIT_CHARSET )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L145) **call_expression** `strCharSetFile.size()`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L145) **if_statement** `if ( strCharSetFile.size() )`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L147) **assignment_expression** `sCharacter.strCharSet = strCharSetFile.c_str()`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L147) **call_expression** `strCharSetFile.c_str()`

### CDlgCharset::OnBnClickedChk100kActivity2 — [L150–153](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L150-L153)

`void CDlgCharset::OnBnClickedChk100kActivity2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::OnBnClickedChk100kActivity — [L155–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L155-L158)

`void CDlgCharset::OnBnClickedChk100kActivity()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::OnBnClickedChk100kSkillPoints — [L159–162](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L159-L162)

`void CDlgCharset::OnBnClickedChk100kSkillPoints()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::OnCbnSelchangeEditClass — [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L163-L166)

`void CDlgCharset::OnCbnSelchangeEditClass()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgCharset::OnBnClickedChkMaxlevel2 — [L168–171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L168-L171)

`void CDlgCharset::OnBnClickedChkMaxlevel2()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

## Global, member initializer and inline expression evidence
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L18) **call_expression** `IMPLEMENT_DYNAMIC(CDlgCharset, CDialog)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L37) **call_expression** `BEGIN_MESSAGE_MAP(CDlgCharset, CDialog)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L38) **call_expression** `ON_BN_CLICKED(IDC_BTN_CHARSET, OnBnClickedBtnCharset)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L39) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_CHK_ALL, OnBnClickedAll)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L41) **call_expression** `ON_BN_CLICKED(IDC_CHK_100K_ACTIVITY2, OnBnClickedChk100kActivity2)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L42) **call_expression** `ON_BN_CLICKED(IDC_CHK_100K_ACTIVITY, OnBnClickedChk100kActivity)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L43) **call_expression** `ON_BN_CLICKED(IDC_CHK_100K_SKILLPOINTS, OnBnClickedChk100kSkillPoints)`
- [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L44) **call_expression** `ON_CBN_SELCHANGE(IDC_EDIT_CLASS, OnCbnSelchangeEditClass)`
- [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L45) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L37)
- [`CheckDlgButton`](../../symbols/eb.md#sym-ebf4d8d9146d5e476313e347519b0aea5ba34944): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L85), [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L86), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L97), [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L98)
- [`CheckRadioButton`](../../symbols/c7.md#sym-c7b804334ce25bc712918bf2f404e58cc6071c5b): [L56](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L56)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L33)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L67)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L45](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L45)
- [`GetFileName`](../../symbols/05.md#sym-057c8cbb4d7ed63cadb52cca613d20c0ec2fbe4f): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L69)
- [`GetPath`](../../symbols/24.md#sym-241f3f5263723308529730fbb2229f7d5728b040): [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L66)
- [`GetSettings`](../../symbols/ec.md#sym-ec6d56cd0290c33c88dd0b1a72cff0d6b26d434a): [L76](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L76), [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L108)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L69)
- [`GetWin_Check`](../../symbols/dc.md#sym-dc16109b2f34ce07d1a29b3f67a5f15bacc6a3ce): [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L82), [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L114), [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L115), [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L116), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L117), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L118), [L119](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L119), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L120), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L121), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L122)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L123), [L138](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L138), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L144)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L18)
- [`IsDlgButtonChecked`](../../symbols/df.md#sym-df3c25d02d92d7a1b5d6832a543b5be1e57b76ae): [L129](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L129), [L133](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L133)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L41), [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L42), [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L43)
- [`ON_CBN_SELCHANGE`](../../symbols/f1.md#sym-f1887ad7bfdd53ec3d6bb26ef1ad04b58fe11d4e): [L44](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L44)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L51](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L51)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L78)
- [`SCHARSET`](../../symbols/a9.md#sym-a9125d4a3e5b6c29b4418aab9d92d66e6888a513): [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L112)
- [`SetWin_Check`](../../symbols/e3.md#sym-e3b1815c4661a3bfef92e276eef076797ac55a61): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L87), [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L88), [L89](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L89), [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L93), [L99](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L99), [L100](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L100), [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L104), [L105](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L105)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L54), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L70)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L53), [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L54), [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L70), [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L127), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L141), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L147)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L125), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L139), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L145)

## Lexical fallback (review macro or parser coverage)
- [L20](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L20) `CDlgCharset::CDlgCharset(CWnd* pParent )`
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L31) `void CDlgCharset::DoDataExchange(CDataExchange* pDX)`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GameEmulator/DlgCharset.cpp#L95) `else`
