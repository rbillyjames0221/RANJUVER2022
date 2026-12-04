# RanSource/GMTool/DlgShopItemEdit.cpp

Source: [RanSource/GMTool/DlgShopItemEdit.cpp](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp)

- Encoding: `utf-8-sig`; lines: 175
- Parsed function definitions: 12; syntax errors: 0
- Project membership: [RanSource/GMTool/GMTool.vcxproj](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.vcxproj)
- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](../../../DIRECTORY_INDEX.md) supplies subsystem context.

Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive.

## Includes
- [L1](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L1) `stdafx.h` — relative-exact: [RanSource/GMTool/stdafx.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/stdafx.h)
- [L5](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L5) `GMTool.h` — relative-exact: [RanSource/GMTool/GMTool.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/GMTool.h)
- [L6](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L6) `DlgShopItemEdit.h` — relative-exact: [RanSource/GMTool/DlgShopItemEdit.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.h)
- [L7](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L7) `Logic/GMToolData.h` — relative-exact: [RanSource/GMTool/Logic/GMToolData.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolData.h)
- [L9](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L9) `EtcFunction.h` — basename-candidate: [RanSource/Lib_Helper/EtcFunction.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Helper/EtcFunction.h)
- [L10](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L10) `GLItemMan.h` — basename-candidate: [RanSource/Lib_Client/G-Logic/GLItemMan.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/Lib_Client/G-Logic/GLItemMan.h)
- [L11](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L11) `DlgItem.h` — relative-exact: [RanSource/GMTool/DlgItem.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgItem.h)
- [L12](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L12) `Logic/GMToolGlobal.h` — relative-exact: [RanSource/GMTool/Logic/GMToolGlobal.h](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/Logic/GMToolGlobal.h)

## Function list
- [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L18-L23) `CDlgShopItemEdit::CDlgShopItemEdit(CWnd* pParent /*=NULL*/, SGMTOOL_SHOP_ITEM* pDATA /*= NULL*/) : CDialog(CDlgShopItemEdit::IDD, pParent) , m_pData( NULL )` → [`CDlgShopItemEdit`](../../symbols/76.md#sym-7630b7103508367aa65461b3e074a5c22ccf13d4)
- [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L25-L27) `CDlgShopItemEdit::~CDlgShopItemEdit()` → [`~CDlgShopItemEdit`](../../symbols/62.md#sym-626635796d1a9043efa8dc6ed180b524977a6637)
- [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L29-L32) `void CDlgShopItemEdit::DoDataExchange(CDataExchange* pDX)` → [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa)
- [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L46-L53) `BOOL CDlgShopItemEdit::OnInitDialog()` → [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025)
- [L55–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L55-L75) `void CDlgShopItemEdit::DataShow()` → [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2)
- [L77–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L77-L116) `BOOL CDlgShopItemEdit::DataSave()` → [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29)
- [L118–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L118-L136) `void CDlgShopItemEdit::OnBnClickedShopitemButtonEditItem()` → [`OnBnClickedShopitemButtonEditItem`](../../symbols/8b.md#sym-8bdc476a0decb916c50e6f4a8bde6c2b4625120b)
- [L138–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L138-L147) `void CDlgShopItemEdit::OnBnClickedShopitemButtonUseDefault()` → [`OnBnClickedShopitemButtonUseDefault`](../../symbols/4f.md#sym-4f3a6a711237509c068a3b5f8e944d0e1d1fb59b)
- [L149–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L149-L154) `void CDlgShopItemEdit::OnBnClickedOk()` → [`OnBnClickedOk`](../../symbols/8b.md#sym-8bf7bd3de0339c7f0eb2dc9a4ff4aca2a362b7a8)
- [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L156-L159) `void CDlgShopItemEdit::OnBnClickedCancel()` → [`OnBnClickedCancel`](../../symbols/c7.md#sym-c7bbe8dd8cbc82975f7b232edc194191e6a6e753)
- [L161–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L161-L167) `void CDlgShopItemEdit::OnEnChangeShopitemEditItemMid()` → [`OnEnChangeShopitemEditItemMid`](../../symbols/4d.md#sym-4d93b9148f8400871c72cf19f9fda53d23ba7e88)
- [L169–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L169-L175) `void CDlgShopItemEdit::OnEnChangeShopitemEditItemSid()` → [`OnEnChangeShopitemEditItemSid`](../../symbols/87.md#sym-87f0872825fcabad0cd4251a165417808533b252)

### CDlgShopItemEdit::CDlgShopItemEdit — [L18–23](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L18-L23)

`CDlgShopItemEdit::CDlgShopItemEdit(CWnd* pParent /*=NULL*/, SGMTOOL_SHOP_ITEM* pDATA /*= NULL*/) : CDialog(CDlgShopItemEdit::IDD, pParent) , m_pData( NULL )`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L22](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L22) **assignment_expression** `m_pData = pDATA`

### CDlgShopItemEdit::~CDlgShopItemEdit — [L25–27](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L25-L27)

`CDlgShopItemEdit::~CDlgShopItemEdit()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.

### CDlgShopItemEdit::DoDataExchange — [L29–32](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L29-L32)

`void CDlgShopItemEdit::DoDataExchange(CDataExchange* pDX)`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L31) **call_expression** `CDialog::DoDataExchange(pDX)`

### CDlgShopItemEdit::OnInitDialog — [L46–53](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L46-L53)

`BOOL CDlgShopItemEdit::OnInitDialog()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L48) **call_expression** `CDialog::OnInitDialog()`
- [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L50) **call_expression** `DataShow()`
- [L52](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L52) **return_statement** `return TRUE;`

### CDlgShopItemEdit::DataShow — [L55–75](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L55-L75)

`void CDlgShopItemEdit::DataShow()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L57) **if_statement** `if ( !m_pData )`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L57) **return_statement** `return;`
- [L57](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L57) **unary_expression** `!m_pData`
- [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L59) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_PRODUCTNUM, m_pData->dwProductNum )`
- [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L60) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID, m_pData->wItemMain )`
- [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L61) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID, m_pData->wItemSub )`
- [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L62) **call_expression** `SetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_NAME, m_pData->szItemName )`
- [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L63) **call_expression** `SetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_DURATION, m_pData->szDuration )`
- [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L64) **call_expression** `SetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_IMAGE, m_pData->szItemImage )`
- [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L65) **call_expression** `SetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_COMMENT, m_pData->szItemComment )`
- [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L66) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_LIST, m_pData->wItemList )`
- [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L67) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_CATEGORY, m_pData->dwCategory )`
- [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L68) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_STOCK, m_pData->dwItemStock )`
- [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L69) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MONEY, m_pData->dwItemMoney )`
- [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L72) **call_expression** `SetWin_Combo_Init( this, IDC_COMBO_PRICE_TYPE, GMTOOL_GLOBAL::strPriceType, 2 )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L74) **binary_expression** `m_pData->dwPriceType - 1`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L74) **binary_expression** `m_pData->dwPriceType - 1 <= 0`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L74) **call_expression** `SetWin_Combo_Sel( this, IDC_COMBO_PRICE_TYPE, m_pData->dwPriceType - 1 <= 0 ? 1 : m_pData->dwPriceType )`
- [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L74) **conditional_expression** `m_pData->dwPriceType - 1 <= 0 ? 1 : m_pData->dwPriceType`

### CDlgShopItemEdit::DataSave — [L77–116](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L77-L116)

`BOOL CDlgShopItemEdit::DataSave()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L79) **if_statement** `if ( !m_pData )`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L79) **return_statement** `return FALSE;`
- [L79](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L79) **unary_expression** `!m_pData`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L81) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID )`
- [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L81) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L82) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID )`
- [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L82) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L83) **call_expression** `GLItemMan::GetInstance()`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L83) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L83) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L84) **if_statement** `if ( !pItem )`
- [L84](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L84) **unary_expression** `!pItem`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L86) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", wMID, wSID )`
- [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L86) **call_expression** `GetSafeHwnd()`
- [L87](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L87) **return_statement** `return FALSE;`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L90) **call_expression** `GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_NAME )`
- [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L90) **init_declarator** `strItemName = GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_NAME )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L91) **call_expression** `GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_DURATION )`
- [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L91) **init_declarator** `strDuration = GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_DURATION )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L92) **call_expression** `GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_IMAGE )`
- [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L92) **init_declarator** `strItemImage = GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_IMAGE )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L93) **call_expression** `GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_COMMENT )`
- [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L93) **init_declarator** `strItemComment = GetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_COMMENT )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L94) **call_expression** `GetWin_Combo_Sel_Text( this, IDC_COMBO_PRICE_TYPE )`
- [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L94) **init_declarator** `strPriceType = GetWin_Combo_Sel_Text( this, IDC_COMBO_PRICE_TYPE )`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L95) **binary_expression** `strItemName.size() <= 0`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L95) **call_expression** `strItemName.size()`
- [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L95) **if_statement** `if ( strItemName.size() <= 0 )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L97) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>" )`
- [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L97) **call_expression** `GetSafeHwnd()`
- [L98](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L98) **return_statement** `return FALSE;`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L101) **call_expression** `StringCchCopy( m_pData->szItemName, SHOP_ITEMNAME_LENGTH, strItemName.c_str() )`
- [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L101) **call_expression** `strItemName.c_str()`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L102) **call_expression** `StringCchCopy( m_pData->szDuration, SHOP_DURATION_LENGTH, strDuration.c_str() )`
- [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L102) **call_expression** `strDuration.c_str()`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L103) **call_expression** `StringCchCopy( m_pData->szItemImage, SHOP_ITEMIMAGE_LENGTH, strItemImage.c_str() )`
- [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L103) **call_expression** `strItemImage.c_str()`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L104) **call_expression** `StringCchCopy( m_pData->szItemComment, SHOP_ITEMCOMMENT_LENGTH, strItemComment.c_str() )`
- [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L104) **call_expression** `strItemComment.c_str()`
- [L107](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L107) **assignment_expression** `m_pData->wItemMain = wMID`
- [L108](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L108) **assignment_expression** `m_pData->wItemSub = wSID`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L109) **assignment_expression** `m_pData->wItemList = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_LIST )`
- [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L109) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_LIST )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L110) **assignment_expression** `m_pData->dwCategory = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_CATEGORY )`
- [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L110) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_CATEGORY )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L111) **assignment_expression** `m_pData->dwItemStock = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_STOCK )`
- [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L111) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_STOCK )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L112) **assignment_expression** `m_pData->dwItemMoney = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MONEY )`
- [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L112) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MONEY )`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L113) **assignment_expression** `m_pData->dwPriceType = GetWin_Combo_Sel(this, IDC_COMBO_PRICE_TYPE,strPriceType.c_str())`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L113) **call_expression** `GetWin_Combo_Sel(this, IDC_COMBO_PRICE_TYPE,strPriceType.c_str())`
- [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L113) **call_expression** `strPriceType.c_str()`
- [L115](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L115) **return_statement** `return TRUE;`

### CDlgShopItemEdit::OnBnClickedShopitemButtonEditItem — [L118–136](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L118-L136)

`void CDlgShopItemEdit::OnBnClickedShopitemButtonEditItem()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L120](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L120) **init_declarator** `dlg( this )`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L121) **binary_expression** `dlg.DoModal() != IDOK`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L121) **call_expression** `dlg.DoModal()`
- [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L121) **if_statement** `if ( dlg.DoModal() != IDOK )`
- [L122](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L122) **return_statement** `return;`
- [L125](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L125) **init_declarator** `sidITEM = dlg.m_SELECTED`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L126) **call_expression** `GLItemMan::GetInstance()`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L126) **call_expression** `GLItemMan::GetInstance().GetItem ( sidITEM )`
- [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L126) **init_declarator** `* pITEM = GLItemMan::GetInstance().GetItem ( sidITEM )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L127) **if_statement** `if ( !pITEM )`
- [L127](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L127) **unary_expression** `!pITEM`
- [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L128) **call_expression** `GetSafeHwnd()`
- [L128–130](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L128-L130) **call_expression** `CDebugSet::MsgBox( GetSafeHwnd(), "<string>", sidITEM.wMainID, sidITEM.wSubID )`
- [L131](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L131) **return_statement** `return;`
- [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L134) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID, sidITEM.wMainID )`
- [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L135) **call_expression** `SetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID, sidITEM.wSubID )`

### CDlgShopItemEdit::OnBnClickedShopitemButtonUseDefault — [L138–147](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L138-L147)

`void CDlgShopItemEdit::OnBnClickedShopitemButtonUseDefault()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L140) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID )`
- [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L140) **init_declarator** `wMID = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_MID )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L141) **call_expression** `GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID )`
- [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L141) **init_declarator** `wSID = GetWin_Num_int( this, IDC_SHOPITEM_EDIT_ITEM_SID )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L142) **call_expression** `GLItemMan::GetInstance()`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L142) **call_expression** `GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L142) **init_declarator** `* pItem = GLItemMan::GetInstance().GetItem( wMID, wSID )`
- [L143](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L143) **if_statement** `if ( pItem )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L145) **call_expression** `SetWin_Text( this, IDC_SHOPITEM_EDIT_ITEM_NAME, pItem->GetName() )`
- [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L145) **call_expression** `pItem->GetName()`

### CDlgShopItemEdit::OnBnClickedOk — [L149–154](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L149-L154)

`void CDlgShopItemEdit::OnBnClickedOk()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L151) **call_expression** `DataSave()`
- [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L151) **if_statement** `if ( DataSave() )`
- [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L152) **call_expression** `CDialog::OnOK()`

### CDlgShopItemEdit::OnBnClickedCancel — [L156–159](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L156-L159)

`void CDlgShopItemEdit::OnBnClickedCancel()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L158) **call_expression** `CDialog::OnCancel()`

### CDlgShopItemEdit::OnEnChangeShopitemEditItemMid — [L161–167](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L161-L167)

`void CDlgShopItemEdit::OnEnChangeShopitemEditItemMid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L163–166](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L163-L166) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SHOPITEM_EDIT_ITEM_MID, IDC_SHOPITEM_EDIT_ITEM_SID, IDC_SHOPITEM_EDIT_ITEMNAME )`

### CDlgShopItemEdit::OnEnChangeShopitemEditItemSid — [L169–175](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L169-L175)

`void CDlgShopItemEdit::OnEnChangeShopitemEditItemSid()`

Ordered static implementation evidence (operations, calls, conditions and returns):
- [L171–174](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L171-L174) **call_expression** `GMTOOL_GLOBAL::DataCheckItem( this, IDC_SHOPITEM_EDIT_ITEM_MID, IDC_SHOPITEM_EDIT_ITEM_SID, IDC_SHOPITEM_EDIT_ITEMNAME )`

## Global, member initializer and inline expression evidence
- [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L16) **call_expression** `IMPLEMENT_DYNAMIC(CDlgShopItemEdit, CDialog)`
- [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L35) **call_expression** `BEGIN_MESSAGE_MAP(CDlgShopItemEdit, CDialog)`
- [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L36) **call_expression** `ON_BN_CLICKED(IDC_SHOPITEM_BUTTON_EDIT_ITEM, OnBnClickedShopitemButtonEditItem)`
- [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L37) **call_expression** `ON_BN_CLICKED(IDC_SHOPITEM_BUTTON_USE_DEFAULT, OnBnClickedShopitemButtonUseDefault)`
- [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L38) **call_expression** `ON_BN_CLICKED(IDOK, OnBnClickedOk)`
- [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L39) **call_expression** `ON_BN_CLICKED(IDCANCEL, OnBnClickedCancel)`
- [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L40) **call_expression** `ON_EN_CHANGE(IDC_SHOPITEM_EDIT_ITEM_MID, OnEnChangeShopitemEditItemMid)`
- [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L41) **call_expression** `ON_EN_CHANGE(IDC_SHOPITEM_EDIT_ITEM_SID, OnEnChangeShopitemEditItemSid)`
- [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L42) **call_expression** `END_MESSAGE_MAP()`

## Call-name cross-reference candidates
- [`BEGIN_MESSAGE_MAP`](../../symbols/19.md#sym-193e036a057b65172149ec3d7dd3b3931eb92a62): [L35](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L35)
- [`DataCheckItem`](../../symbols/0d.md#sym-0d1364c7ca58f3ff509936142490378db2b3db62): [L163](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L163), [L171](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L171)
- [`DataSave`](../../symbols/d0.md#sym-d093ec0cc2af56538a321499f7d111b2056ccf29): [L151](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L151)
- [`DataShow`](../../symbols/08.md#sym-08aff631672c176ef6531f576552055dacfea4a2): [L50](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L50)
- [`DoDataExchange`](../../symbols/69.md#sym-69069457769ac060909fbc27431c935483e7e4fa): [L31](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L31)
- [`DoModal`](../../symbols/57.md#sym-57ec982ac977efeb44492e24593975f786622238): [L121](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L121)
- [`END_MESSAGE_MAP`](../../symbols/6c.md#sym-6cc4c16e9e6976270bc96a0d507f6fb6f498ede6): [L42](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L42)
- [`GetInstance`](../../symbols/c1.md#sym-c1fc191bd74a6f60cd1113917cccf33f6eb445b9): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L83), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L126), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L142)
- [`GetItem`](../../symbols/46.md#sym-4690905761195075f97442f0ff6760ce2a90fe99): [L83](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L83), [L126](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L126), [L142](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L142)
- [`GetName`](../../symbols/01.md#sym-01f8bd9c812e8ae4c9e97f41fdc55561372b27d6): [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L145)
- [`GetSafeHwnd`](../../symbols/2e.md#sym-2e6ad3a62c7a8912d4079975e4d7456e1ef21c92): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L86), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L97), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L128)
- [`GetWin_Combo_Sel`](../../symbols/3d.md#sym-3d550ced4e399c8ee52d09d1e7e3eb3d66153bed): [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L113)
- [`GetWin_Combo_Sel_Text`](../../symbols/28.md#sym-2838b3a074200d8b46845d317d28af463fdcebec): [L94](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L94)
- [`GetWin_Num_int`](../../symbols/07.md#sym-0770dc8aec616639e878512b869cf758719ec728): [L81](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L81), [L82](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L82), [L109](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L109), [L110](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L110), [L111](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L111), [L112](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L112), [L140](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L140), [L141](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L141)
- [`GetWin_Text`](../../symbols/0a.md#sym-0aada5a3225ac4abc06d0a46426a8c6fe4677065): [L90](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L90), [L91](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L91), [L92](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L92), [L93](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L93)
- [`IMPLEMENT_DYNAMIC`](../../symbols/60.md#sym-60b9b8146600bf48f34f6be8836c8b4d45f70f12): [L16](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L16)
- [`MsgBox`](../../symbols/81.md#sym-81efa52f20ba21bac9667c66dff561b537f4cf86): [L86](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L86), [L97](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L97), [L128](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L128)
- [`ON_BN_CLICKED`](../../symbols/a8.md#sym-a8acc2d2527d7d8cbafcb17721f5ea53bdb0c46b): [L36](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L36), [L37](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L37), [L38](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L38), [L39](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L39)
- [`ON_EN_CHANGE`](../../symbols/f7.md#sym-f7be6045c542c88eca9bf9b1642b0cb3aba53e71): [L40](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L40), [L41](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L41)
- [`OnCancel`](../../symbols/25.md#sym-2531e76c7d8e4d29da2e94adc95a04a391bd6768): [L158](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L158)
- [`OnInitDialog`](../../symbols/ca.md#sym-cab6dbd68654f17f9c864e4b619da33ad2f44025): [L48](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L48)
- [`OnOK`](../../symbols/03.md#sym-03f271ca68b6b90a0ce8dc65c45bbf65b4098c1d): [L152](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L152)
- [`SetWin_Combo_Init`](../../symbols/47.md#sym-47c7e4e32b2cc7b9f27b7eaaeaa6756458954709): [L72](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L72)
- [`SetWin_Combo_Sel`](../../symbols/15.md#sym-15314add2f0ee5869c108e25673bbbe3fdefb677): [L74](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L74)
- [`SetWin_Num_int`](../../symbols/66.md#sym-6637a6b369d5f67967f840f752f67c24060bce0e): [L59](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L59), [L60](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L60), [L61](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L61), [L66](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L66), [L67](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L67), [L68](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L68), [L69](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L69), [L134](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L134), [L135](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L135)
- [`SetWin_Text`](../../symbols/6f.md#sym-6f785900ab05dff9aa7a7452af0e8d7107feb45f): [L62](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L62), [L63](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L63), [L64](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L64), [L65](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L65), [L145](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L145)
- [`StringCchCopy`](../../symbols/b8.md#sym-b8b9ce48a711c6aa609b3203882df714c3b87b3a): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L104)
- [`c_str`](../../symbols/ac.md#sym-ac892b11ea226ec5065fc4d41221325a7d791066): [L101](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L101), [L102](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L102), [L103](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L103), [L104](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L104), [L113](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L113)
- [`size`](../../symbols/89.md#sym-89368e1d68015693ab48ee189d0632cb5d6edfb3): [L95](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L95)

## Lexical fallback (review macro or parser coverage)
- [L18](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L18) `CDlgShopItemEdit::CDlgShopItemEdit(CWnd* pParent , SGMTOOL_SHOP_ITEM* pDATA )`
- [L29](https://github.com/rbillyjames0221/RANJUVER2022/blob/e1ba48e55d97cf692338888fc7eaf463ac257d2e/RanSource/GMTool/DlgShopItemEdit.cpp#L29) `void CDlgShopItemEdit::DoDataExchange(CDataExchange* pDX)`
