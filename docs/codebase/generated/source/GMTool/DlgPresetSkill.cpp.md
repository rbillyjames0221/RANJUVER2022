# RanSource/GMTool/DlgPresetSkill.cpp

Source: [RanSource/GMTool/DlgPresetSkill.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp)

- Encoding: `utf-8-sig`; lines: 173
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L6) `DlgPresetSkill.h` — relative-exact: [RanSource/GMTool/DlgPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L7) `Logic/GMToolPresetSkill.h` — relative-exact: [RanSource/GMTool/Logic/GMToolPresetSkill.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolPresetSkill.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L10) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L11) `DlgPresetSkillEdit.h` — relative-exact: [RanSource/GMTool/DlgPresetSkillEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkillEdit.h)
- [L13](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L13) `HLibDataConvert.h` — basename-candidate: [RanSource/Lib_Helper/HLibDataConvert.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/HLibDataConvert.h)

## Function list
- [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L19-L23) `CDlgPresetSkill::CDlgPresetSkill(CWnd* pParent /*=NULL*/) : CDialog(CDlgPresetSkill::IDD, pParent)` → [`CDlgPresetSkill`](../../symbols/77.md#sym-7770570893e442ee32efd4a5861bc55379890be8)
- [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L25-L27) `CDlgPresetSkill::~CDlgPresetSkill()` → [`~CDlgPresetSkill`](../../symbols/d1.md#sym-d166c8ced74644ebc39f1d0e8fda7aeaae70a284)
- [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L29-L33) `void CDlgPresetSkill::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L47–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L47-L60) `BOOL CDlgPresetSkill::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L62–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L62-L79) `void CDlgPresetSkill::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L81–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L81-L103) `void CDlgPresetSkill::DataEdit()` → [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622)
- [L105–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L105-L130) `void CDlgPresetSkill::OnBnClickedPresetSkillButtonNew()` → [`OnBnClickedPresetSkillButtonNew`](../../symbols/73.md#sym-7399af6c24ecd2dcd5e55a224355ac6cc5ce697a)
- [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L132-L135) `void CDlgPresetSkill::OnBnClickedPresetSkillButtonEdit()` → [`OnBnClickedPresetSkillButtonEdit`](../../symbols/be.md#sym-be22eef9aca8f2b93c6e72bbc404bf079296cf34)
- [L137–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L137-L150) `void CDlgPresetSkill::OnBnClickedPresetSkillButtonDelete()` → [`OnBnClickedPresetSkillButtonDelete`](../../symbols/26.md#sym-2628bf134c1518b609aed10d87782f413022b731)
- [L152–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L152-L158) `void CDlgPresetSkill::OnBnClickedPresetSkillButtonClear()` → [`OnBnClickedPresetSkillButtonClear`](../../symbols/f8.md#sym-f8746f721e700cc976f0cf3dcba9ed47c95ae717)
- [L160–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L160-L164) `void CDlgPresetSkill::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L166–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L166-L173) `void CDlgPresetSkill::OnNMDblclkListPresetSkill(NMHDR *pNMHDR, LRESULT *pResult)` → [`OnNMDblclkListPresetSkill`](../../symbols/ec.md#sym-ec363d03e5a685d990b39cd7c11cff3a6aa325da)

### CDlgPresetSkill::CDlgPresetSkill — [L19–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L19-L23)

`CDlgPresetSkill::CDlgPresetSkill(CWnd* pParent /*=NULL*/) : CDialog(CDlgPresetSkill::IDD, pParent)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgPresetSkill::~CDlgPresetSkill — [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L25-L27)

`CDlgPresetSkill::~CDlgPresetSkill()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgPresetSkill::DoDataExchange — [L29–33](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L29-L33)

`void CDlgPresetSkill::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L31) **call_expression** `CDialog::DoDataExchange(pDX)`
- [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L32) **call_expression** `DDX_Control(pDX, IDC_LIST_PRESET_SKILL, m_List )`

### CDlgPresetSkill::OnInitDialog — [L47–60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L47-L60)

`BOOL CDlgPresetSkill::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L49) **call_expression** `CDialog::OnInitDialog()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52) **binary_expression** `m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52) **call_expression** `m_List.GetExtendedStyle()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52) **call_expression** `m_List.SetExtendedStyle ( m_List.GetExtendedStyle() \| LVS_EX_FULLROWSELECT \| LVS_EX_GRIDLINES )`
- [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L53) **call_expression** `m_List.GetClientRect ( &rectCtrl )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L54) **binary_expression** `( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L54) **binary_expression** `20* ( rectCtrl.right - rectCtrl.left )`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L54) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L54) **call_expression** `m_List.InsertColumn( 0, "<string>", LVCFMT_LEFT, ( 20* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L55) **binary_expression** `( 75* ( rectCtrl.right - rectCtrl.left ) ) / 100`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L55) **binary_expression** `75* ( rectCtrl.right - rectCtrl.left )`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L55) **binary_expression** `rectCtrl.right - rectCtrl.left`
- [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L55) **call_expression** `m_List.InsertColumn( 1, "<string>", LVCFMT_LEFT, ( 75* ( rectCtrl.right - rectCtrl.left ) ) / 100 )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L57) **call_expression** `DataShow()`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L59) **return_statement** `return TRUE;`

### CDlgPresetSkill::DataShow — [L62–79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L62-L79)

`void CDlgPresetSkill::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L64) **call_expression** `m_List.DeleteAllItems()`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L65) **call_expression** `m_List.SetRedraw( FALSE )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L67) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L67) **init_declarator** `mapPreset = CGMToolPresetSkill::GetInstance().m_MapPresetSkill`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L68) **call_expression** `mapPreset.begin()`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L68) **init_declarator** `iter_start = mapPreset.begin()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **binary_expression** `iter_start != mapPreset.end()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **call_expression** `mapPreset.end()`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **for_statement** `for ( int i=0; iter_start != mapPreset.end(); ++iter_start, ++i )`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **init_declarator** `i=0`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **update_expression** `++i`
- [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70) **update_expression** `++iter_start`
- [L71](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L71) **init_declarator** `&sPRESET = (*iter_start).second`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73) **call_expression** `_HLIB::cstring_dword( sPRESET.wID )`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73) **call_expression** `_HLIB::cstring_dword( sPRESET.wID ).GetString()`
- [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73) **call_expression** `m_List.InsertItem( i, _HLIB::cstring_dword( sPRESET.wID ).GetString() )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L74) **call_expression** `m_List.SetItemText( i, 1, sPRESET.strNAME.c_str() )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L74) **call_expression** `sPRESET.strNAME.c_str()`
- [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L75) **call_expression** `m_List.SetItemData ( i, sPRESET.wID )`
- [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L78) **call_expression** `m_List.SetRedraw( TRUE )`

### CDlgPresetSkill::DataEdit — [L81–103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L81-L103)

`void CDlgPresetSkill::DataEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L83) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L83) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L83) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L84) **binary_expression** `nSelect == -1`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L84) **if_statement** `if( nSelect == -1 )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L84) **return_statement** `return;`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L85) **call_expression** `m_List.GetItemData ( nSelect )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L85) **cast_expression** `(WORD) m_List.GetItemData ( nSelect )`
- [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L85) **init_declarator** `wID = (WORD) m_List.GetItemData ( nSelect )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L87) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L87) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSkillGet( wID )`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L87) **init_declarator** `* pPreset = CGMToolPresetSkill::GetInstance().PresetSkillGet( wID )`
- [L88](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L88) **if_statement** `if ( pPreset )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L90) **binary_expression** `dlg.DoModal() == IDOK`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L90) **call_expression** `dlg.DoModal()`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L90) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L91) **call_expression** `DataShow()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93) **binary_expression** `nItem<m_List.GetItemCount()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93) **call_expression** `m_List.GetItemCount()`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++)`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93) **init_declarator** `nItem=0`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93) **update_expression** `nItem++`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L94) **call_expression** `m_List.GetItemData( nItem )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L94) **init_declarator** `dwID = m_List.GetItemData( nItem )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L95) **binary_expression** `dwID == wID`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L95) **if_statement** `if( dwID == wID )`
- [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L96) **call_expression** `m_List.EnsureVisible( nItem, TRUE )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L97) **call_expression** `m_List.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98) **call_expression** `m_List.GetDlgCtrlID()`

### CDlgPresetSkill::OnBnClickedPresetSkillButtonNew — [L105–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L105-L130)

`void CDlgPresetSkill::OnBnClickedPresetSkillButtonNew()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L107) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L107) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSkillNewID()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L107) **init_declarator** `wID = CGMToolPresetSkill::GetInstance().PresetSkillNewID()`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L108) **binary_expression** `wID == MAX_PRESET_SKILL_ID`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L108) **if_statement** `if( wID == MAX_PRESET_SKILL_ID )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L109) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", MAX_PRESET_SKILL_ID )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L109) **call_expression** `GetSafeHwnd()`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L110) **return_statement** `return;`
- [L114](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L114) **assignment_expression** `sPreset.wID = wID`
- [L116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L116) **init_declarator** `dlg( &sPreset, this)`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L117) **binary_expression** `dlg.DoModal() == IDOK`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L117) **call_expression** `dlg.DoModal()`
- [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L117) **if_statement** `if ( dlg.DoModal() == IDOK )`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L118) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L118) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSkillAdd( sPreset )`
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L120) **call_expression** `DataShow()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121) **binary_expression** `nItem<m_List.GetItemCount()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121) **call_expression** `m_List.GetItemCount()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121) **for_statement** `for( int nItem=0; nItem<m_List.GetItemCount(); nItem++)`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121) **init_declarator** `nItem=0`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121) **update_expression** `nItem++`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L122) **call_expression** `m_List.GetItemData( nItem )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L122) **init_declarator** `dwID = m_List.GetItemData( nItem )`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L123) **binary_expression** `dwID == wID`
- [L123](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L123) **if_statement** `if( dwID == wID )`
- [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L124) **call_expression** `m_List.EnsureVisible( nItem, TRUE )`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L125) **call_expression** `m_List.SetItemState( nItem, LVIS_SELECTED, LVIS_SELECTED )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126) **call_expression** `m_List.GetDlgCtrlID()`

### CDlgPresetSkill::OnBnClickedPresetSkillButtonEdit — [L132–135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L132-L135)

`void CDlgPresetSkill::OnBnClickedPresetSkillButtonEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L134) **call_expression** `DataEdit()`

### CDlgPresetSkill::OnBnClickedPresetSkillButtonDelete — [L137–150](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L137-L150)

`void CDlgPresetSkill::OnBnClickedPresetSkillButtonDelete()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L139) **binary_expression** `LVNI_ALL \| LVNI_SELECTED`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L139) **call_expression** `m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L139) **init_declarator** `nSelect = m_List.GetNextItem(-1, LVNI_ALL \| LVNI_SELECTED)`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L140) **binary_expression** `nSelect == -1`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L140) **if_statement** `if( nSelect == -1 )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L140) **return_statement** `return;`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L141) **call_expression** `m_List.GetItemData ( nSelect )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L141) **cast_expression** `(WORD) m_List.GetItemData ( nSelect )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L141) **init_declarator** `wID = (WORD) m_List.GetItemData ( nSelect )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L142) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L142) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSkillDel( wID )`
- [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L144) **call_expression** `DataShow()`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L146) **binary_expression** `nSelect > 1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L146) **binary_expression** `nSelect-1`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L146) **conditional_expression** `nSelect > 1? nSelect-1:nSelect`
- [L146](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L146) **init_declarator** `nNewSelect = nSelect > 1? nSelect-1:nSelect`
- [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L147) **call_expression** `m_List.EnsureVisible( nNewSelect, TRUE )`
- [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L148) **call_expression** `m_List.SetItemState( nNewSelect, LVIS_SELECTED, LVIS_SELECTED )`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149) **call_expression** `GetDlgItem(m_List.GetDlgCtrlID())`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149) **call_expression** `GotoDlgCtrl(GetDlgItem(m_List.GetDlgCtrlID()))`
- [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149) **call_expression** `m_List.GetDlgCtrlID()`

### CDlgPresetSkill::OnBnClickedPresetSkillButtonClear — [L152–158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L152-L158)

`void CDlgPresetSkill::OnBnClickedPresetSkillButtonClear()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154) **binary_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154) **call_expression** `CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" )`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154) **call_expression** `GetSafeHwnd()`
- [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154) **if_statement** `if ( CDebugSet::MsgBoxYesNo( GetSafeHwnd(), "<string>" ) == IDYES )`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L155) **call_expression** `CGMToolPresetSkill::GetInstance()`
- [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L155) **call_expression** `CGMToolPresetSkill::GetInstance().PresetSkillDelAll()`
- [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L156) **call_expression** `DataShow()`

### CDlgPresetSkill::OnBnClickedOk — [L160–164](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L160-L164)

`void CDlgPresetSkill::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L163) **call_expression** `CDialog::OnOK()`

### CDlgPresetSkill::OnNMDblclkListPresetSkill — [L166–173](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L166-L173)

`void CDlgPresetSkill::OnNMDblclkListPresetSkill(NMHDR *pNMHDR, LRESULT *pResult)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L168) **call_expression** `reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L168) **init_declarator** `pNMItemActivate = reinterpret_cast<LPNMITEMACTIVATE>(pNMHDR)`
- [L170](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L170) **assignment_expression** `*pResult = 0`
- [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L172) **call_expression** `DataEdit()`

## Global, member initializer and inline expression evidence
- [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L17) **call_expression** `IMPLEMENT_DYNAMIC(CDlgPresetSkill, CDialog)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L36) **call_expression** `BEGIN_MESSAGE_MAP(CDlgPresetSkill, CDialog)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L37) **call_expression** `ON_BN_CLICKED(IDC_PRESET_SKILL_BUTTON_NEW, OnBnClickedPresetSkillButtonNew)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L38) **call_expression** `ON_BN_CLICKED(IDC_PRESET_SKILL_BUTTON_EDIT, OnBnClickedPresetSkillButtonEdit)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L39) **call_expression** `ON_BN_CLICKED(IDC_PRESET_SKILL_BUTTON_DELETE, OnBnClickedPresetSkillButtonDelete)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L40) **call_expression** `ON_BN_CLICKED(IDC_PRESET_SKILL_BUTTON_CLEAR, OnBnClickedPresetSkillButtonClear)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L41) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L42) **call_expression** `ON_NOTIFY(NM_DBLCLK, IDC_LIST_PRESET_SKILL, OnNMDblclkListPresetSkill)`
- [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L43) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L36)
- [`DDX_Control`](../../symbols/a8.md#sym-a86043129e01362fd697fe634b959629b4bafb16): [L32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L32)
- [`DataEdit`](../../symbols/b2.md#sym-b2e82284737c6aa386eedd55e2017c71605d7622): [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L134), [L172](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L172)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L57), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L91), [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L120), [L144](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L144), [L156](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L156)
- [`DeleteAllItems`](../../symbols/d2.md#sym-d2ac410276c2ac5600368d24a23ddafea87cbc13): [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L64)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L31)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L90), [L117](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L117)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L43](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L43)
- [`EnsureVisible`](../../symbols/94.md#sym-949588cf2052fe7ad510b7ed0051e3a2e6970527): [L96](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L96), [L124](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L124), [L147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L147)
- [`GetClientRect`](../../symbols/c5.md#sym-c528f47761678fb9f6bd1d068e0f770fecd4e170): [L53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L53)
- [`GetDlgCtrlID`](../../symbols/90.md#sym-90560121e7ea663c3c1acd7f94ff0031e314d00b): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149)
- [`GetDlgItem`](../../symbols/14.md#sym-147205229170afc5d39af346378739e82ced87bc): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149)
- [`GetExtendedStyle`](../../symbols/5d.md#sym-5d48af2950e9cc6b8c9fee27f2a7ae2151eb7d88): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L67), [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L87), [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L107), [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L118), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L142), [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L155)
- [`GetItemCount`](../../symbols/34.md#sym-3423b97e0dbcc554d5f46b2fb828d3df853701ef): [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L93), [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L121)
- [`GetItemData`](../../symbols/f1.md#sym-f1970c504b50d4c2e377449212482bec04b9c6a0): [L85](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L85), [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L94), [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L122), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L141)
- [`GetNextItem`](../../symbols/3b.md#sym-3b51b47d1041e15bcfe8e460f42f208d86bc822c): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L83), [L139](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L139)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L109), [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154)
- [`GetString`](../../symbols/94.md#sym-94e9214392817ec6531ffef9bb4a8405ee41db9b): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73)
- [`GotoDlgCtrl`](../../symbols/b9.md#sym-b94aa393dcacdb444cdda64893c52becaef05bb0): [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L98), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L126), [L149](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L149)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L17](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L17)
- [`InsertColumn`](../../symbols/8b.md#sym-8b19d709fba3df5ec2ba208bb9734b6e1a65e66b): [L54](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L54), [L55](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L55)
- [`InsertItem`](../../symbols/6b.md#sym-6b72b1db634252a4f472f40937c9d35041457b76): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L109)
- [`MsgBoxYesNo`](../../symbols/0a.md#sym-0a4d291612ce4fb64260f21f644bf47ffa0e8688): [L154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L154)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L39), [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L41)
- [`ON_NOTIFY`](../../symbols/c4.md#sym-c4737939c11964e47d8a042f85aa2e2ae1bdeeb6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L42)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L49](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L49)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L163)
- [`PresetSkillAdd`](../../symbols/cc.md#sym-ccef7837a24bf3d9b1d7d1611b48335dc4f24e4e): [L118](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L118)
- [`PresetSkillDel`](../../symbols/32.md#sym-32b935a3a5f6517ab42d4f4995e47d069f1dcba2): [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L142)
- [`PresetSkillDelAll`](../../symbols/99.md#sym-99d3b6aa43fde31d5eaf13e0e0f3f3dbabe7cb19): [L155](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L155)
- [`PresetSkillGet`](../../symbols/1f.md#sym-1ff62d61f7ec46e4252a04a8ac81059f4170e92a): [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L87)
- [`PresetSkillNewID`](../../symbols/11.md#sym-116d31bf6cfe65c8d1215ab5cde7921c4e964435): [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L107)
- [`SetExtendedStyle`](../../symbols/9e.md#sym-9e8a5f5bb0fdffb38954c4877212532a6b73cfad): [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L52)
- [`SetItemData`](../../symbols/69.md#sym-69c69d1f3d26576ea0963f84327b645f2c3ad0f6): [L75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L75)
- [`SetItemState`](../../symbols/8e.md#sym-8e520b99341a3d3d343acbd73ca16945501e1c91): [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L97), [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L125), [L148](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L148)
- [`SetItemText`](../../symbols/82.md#sym-8246c92a29dd234d1ddbaffac250518eb86438be): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L74)
- [`SetRedraw`](../../symbols/1b.md#sym-1bc292a56919611254e1e8ed72e1742546d60a98): [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L65), [L78](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L78)
- [`begin`](../../symbols/8c.md#sym-8cbd0a74c6efdb39943b290bb82c9d6b2a6ee5a6): [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L68)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L74)
- [`cstring_dword`](../../symbols/14.md#sym-14fc62cb8fc04c2a166ff8fd21077d3b07c9de4b): [L73](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L73)
- [`end`](../../symbols/7a.md#sym-7a92f3d26362d6557d5701de77a63a01df61e57f): [L70](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L70)
- [`reinterpret_cast`](../../symbols/5f.md#sym-5f0bb85f197fe7d03bb8e260473ce758e9bc725e): [L168](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L168)

## Lexical fallback (review macro or parser coverage)
- [L19](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L19) `CDlgPresetSkill::CDlgPresetSkill(CWnd* pParent )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L29) `void CDlgPresetSkill::DoDataExchange(CDataExchange* pDX)`
- [L166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgPresetSkill.cpp#L166) `void CDlgPresetSkill::OnNMDblclkListPresetSkill(NMHDR *pNMHDR, LRESULT *pResult)`
